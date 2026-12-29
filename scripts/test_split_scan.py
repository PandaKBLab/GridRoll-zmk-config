#!/usr/bin/env python3
"""Run both pinned split transports with a fake controller, independent of a BLE radio."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("--source", required=True, type=Path)
parser.add_argument("--peripheral", required=True, type=Path)
args = parser.parse_args()
source = args.source.read_text(encoding="utf-8")
peripheral = args.peripheral.read_text(encoding="utf-8")


def function(signature):
    begin = source.index(signature + " {")
    return source[begin:source.index("\n}", begin) + 2]


# Exercise the code that will actually be compiled, including slot cleanup.
functions = source[source.index("static uint8_t scan_retries;"):source.index("static int stop_scanning(void) {")]
functions += "\n".join(function(signature) for signature in (
    "static int stop_scanning(void)",
    "static bool split_central_eir_found(const bt_addr_le_t *addr)",
    "static int start_scanning(void)",
    "static void split_central_disconnected(struct bt_conn *conn, uint8_t reason)",
))

# Include the real retry worker, transport enable/disable and connection callbacks.
# Recycled slots are not link events, including after a failed start.
assert ".recycled =" not in peripheral
functions += "\n" + peripheral[peripheral.index("static bool low_duty_advertising"):
                                peripheral.index("static void security_changed")]
functions += peripheral[peripheral.index("static int split_peripheral_bt_set_enabled"):
                        peripheral.index("static void notify_transport_status(void);")]

fixture = r"""
#include <assert.h>
#include <errno.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

#define LOG_DBG(...) ((void)0)
#define LOG_INF(...) ((void)0)
#define LOG_ERR(...) ((void)0)
#define LOG_WRN(...) ((void)0)
#define IS_ENABLED(x) 0
#define CONFIG_ZMK_SPLIT_BLE_CENTRAL_PERIPHERALS 1
#define CONFIG_ZMK_SPLIT_BLE_PREF_INT 6
#define CONFIG_ZMK_SPLIT_BLE_PREF_LATENCY 0
#define CONFIG_ZMK_SPLIT_BLE_PREF_TIMEOUT 400
#define BT_LE_SCAN_TYPE_PASSIVE 0
#define BT_LE_SCAN_OPT_FILTER_DUPLICATE 1
#define BT_GAP_MS_TO_SCAN_INTERVAL(ms) ((ms) * 1000 / 625)
#define BT_GAP_US_TO_SCAN_WINDOW(us) ((us) / 625)
#define BT_LE_SCAN_PARAM_INIT(t, o, i, w) {t, o, i, w, 0}
#define BT_LE_CONN_PARAM(lo, hi, lat, to) (&(struct bt_le_conn_param){lo, hi, lat, to})
#define BT_CONN_LE_CREATE_CONN 0
#define BT_ADDR_LE_STR_LEN 32
#define bt_addr_le_to_str(addr, buf, size) ((void)(buf))
#define k_work_submit(work) ((void)0)

typedef int bt_addr_le_t;
struct bt_conn { int id; };
struct bt_le_conn_param { int lo, hi, latency, timeout; };
struct bt_le_scan_param { int type, options, interval, window, timeout; };
enum { PERIPHERAL_SLOT_STATE_OPEN, PERIPHERAL_SLOT_STATE_CONNECTING };
struct peripheral_slot { struct bt_conn *conn; int state; };
static struct peripheral_slot peripherals[1];
static struct bt_conn left, host;
static bool is_enabled, is_scanning, reserved;
static int starts, stops, start_error, stop_error, create_error;
static int start_scanning(void);
static void split_central_device_found(void) {}

struct k_work { int unused; };
struct delayed { void (*run)(struct k_work *); int ms; };
#define K_WORK_DELAYABLE_DEFINE(name, fn) struct delayed name = {fn, -1}
#define K_NO_WAIT 0
#define K_MSEC(ms) (ms)
static void k_work_cancel_delayable(struct delayed *w) { w->ms = -1; }
static void k_work_reschedule(struct delayed *w, int ms) { w->ms = ms; }
static void k_work_schedule(struct delayed *w, int ms) { if (w->ms < 0) w->ms = ms; }
static void fire(struct delayed *w, int delay) {
    assert(delay >= 0 && w->ms == delay);
    w->ms = -1;
    w->run(NULL);
}

#define BT_HCI_ERR_ADV_TIMEOUT 0x3c
#define bt_conn_foreach(type, fn, data) ((void)0)
#define bt_conn_disconnect(c, reason) 0
#define bt_le_adv_stop() 0
struct zmk_split_peripheral_status_changed { bool connected; };
static bool is_connected, is_bonded = true, last_low;
static int adv_error, adverts;
static int start_advertising(bool low) {
    assert(!is_connected);
    ++adverts;
    last_low = low;
    return adv_error;
}
static void raise_zmk_split_peripheral_status_changed(struct zmk_split_peripheral_status_changed e) {
    assert(e.connected == is_connected);
}

static int bt_le_scan_start(const struct bt_le_scan_param *p, void (*cb)(void)) {
    assert(cb == split_central_device_found && is_enabled && !peripherals[0].conn);
    assert(p->type == BT_LE_SCAN_TYPE_PASSIVE && p->options == BT_LE_SCAN_OPT_FILTER_DUPLICATE);
    assert(p->interval == 400 && p->window == 20 && p->timeout == 0);
    ++starts;
    return start_error;
}
static int bt_le_scan_stop(void) {
    ++stops;
    return stop_error;
}
static int reserve_peripheral_slot(const bt_addr_le_t *addr) {
    if (reserved || *addr != 1) return -1;
    peripherals[0].state = PERIPHERAL_SLOT_STATE_CONNECTING;
    reserved = true;
    return 0;
}
static int release_peripheral_slot(int i) {
    assert(i == 0 && reserved);
    peripherals[i].conn = NULL;
    peripherals[i].state = PERIPHERAL_SLOT_STATE_OPEN;
    reserved = false;
    return 0;
}
static int release_peripheral_slot_for_conn(struct bt_conn *conn) {
    return conn == peripherals[0].conn ? release_peripheral_slot(0) : -1;
}
static int bt_conn_le_create(const bt_addr_le_t *addr, int mode,
                             struct bt_le_conn_param *p, struct bt_conn **out) {
    assert(*addr == 1 && mode == 0 && !is_scanning && reserved);
    assert(p->lo == 6 && p->hi == 6 && p->latency == 0 && p->timeout == 400);
    if (!create_error) *out = &left;
    return create_error;
}
"""

checks = r"""
static void wake_in_either_order(bool left_first) {
    const bt_addr_le_t peer = 1;
    if (!left_first) {
        is_enabled = true;
        assert(start_scanning() == 0 && is_scanning);
    }
    split_peripheral_bt_set_enabled(true);
    fire(&advertising_work, 0);
    assert(!last_low && advertising_work.ms < 0);
    if (left_first) {
        // The right half is still asleep at the end of directed advertising.
        assert(!is_enabled && !is_scanning);
        connected(&left, BT_HCI_ERR_ADV_TIMEOUT);
        adv_error = -EINVAL;  // old directed connection still referenced
        fire(&advertising_work, 50);
        assert(last_low);
        adv_error = 0;
        fire(&advertising_work, 100);
        assert(last_low && advertising_work.ms < 0);
        is_enabled = true;
        start_error = -EBUSY;
        assert(start_scanning() < 0 && !is_scanning);
        start_error = 0;
        fire(&scan_retry_work, 100);
    }
    assert(is_scanning);
    split_central_eir_found(&peer);
    assert(peripherals[0].conn == &left && !is_scanning);
    connected(&left, 0);
    int a = adverts, n = starts;
    advertising_cb(NULL);
    retry_scan(NULL);
    assert(adverts == a && starts == n && advertising_work.ms < 0 && scan_retry_work.ms < 0);
    disconnected(&left, 8);
    fire(&advertising_work, 50);
    assert(!last_low);
    split_peripheral_bt_set_enabled(false);
    is_enabled = false;
    split_central_disconnected(&left, 8);
}

static void failed_starts(void) {
    int errors[] = {-ENOMEM, -EBUSY, -ENOBUFS, -EAGAIN, -EINVAL, -EPERM};
    for (unsigned i = 0; i < sizeof(errors) / sizeof(errors[0]); ++i) {
        is_bonded = true;
        adv_error = errors[i];
        start_error = errors[i];
        is_enabled = true;
        split_peripheral_bt_set_enabled(true);
        fire(&advertising_work, 0);
        assert(start_scanning() < 0);
        for (int ms = 100; ms <= 3200; ms *= 2) {
            if (adv_error != -EPERM) fire(&advertising_work, ms);
            if (start_error != -EINVAL) fire(&scan_retry_work, ms);
        }
        assert(advertising_work.ms < 0 && scan_retry_work.ms < 0 && !is_scanning);
        is_enabled = false;
        stop_scanning();
        split_peripheral_bt_set_enabled(false);
    }
    is_bonded = false;
    adv_error = -EINVAL;
    split_peripheral_bt_set_enabled(true);
    fire(&advertising_work, 0);
    assert(advertising_work.ms < 0);
    adv_error = -EALREADY;
    advertising_cb(NULL);
    assert(advertising_work.ms < 0);
    adv_error = start_error = -ENOMEM;
    advertising_cb(NULL);
    is_enabled = true;
    assert(start_scanning() < 0 && scan_retry_work.ms == 100 && advertising_work.ms == 100);
    is_enabled = false;
    stop_scanning();
    split_peripheral_bt_set_enabled(false);
    int n = starts, a = adverts;
    retry_scan(NULL);
    advertising_cb(NULL);
    assert(n == starts && a == adverts && advertising_work.ms < 0 && scan_retry_work.ms < 0);
    is_enabled = true;
    peripherals[0].state = PERIPHERAL_SLOT_STATE_CONNECTING;
    retry_scan(NULL);
    assert(n == starts && scan_retry_work.ms < 0);
    peripherals[0].state = PERIPHERAL_SLOT_STATE_OPEN;
    is_enabled = false;
}

int main(void) {
    const bt_addr_le_t peer = 1, unknown = 2;
    assert(start_scanning() == 0 && starts == 0);
    is_enabled = true;
    start_error = -1;
    assert(start_scanning() < 0 && !is_scanning);
    start_error = 0;
    assert(start_scanning() == 0 && starts == 2 && is_scanning);
    assert(start_scanning() == 0 && starts == 2);
    split_central_eir_found(&unknown);
    assert(stops == 0 && is_scanning);
    stop_error = -1;
    split_central_eir_found(&peer);
    assert(!reserved && starts == 3 && is_scanning);
    stop_error = 0;
    create_error = -1;
    split_central_eir_found(&peer);
    assert(!reserved && starts == 4 && is_scanning);
    create_error = 0;
    for (int i = 0; i < 50; i++) {
        split_central_eir_found(&peer);
        assert(peripherals[0].conn == &left && !is_scanning);
        split_central_disconnected(&host, 0x13);
        assert(!is_scanning && starts == 4 + i && peripherals[0].conn == &left);
        split_central_disconnected(&left, 0x08);
        assert(is_scanning && !reserved && starts == 5 + i);
    }
    split_central_eir_found(&peer);
    is_enabled = false;
    split_central_disconnected(&left, 0x13);
    assert(!is_scanning && !reserved && starts == 54);
    wake_in_either_order(true);
    wake_in_either_order(false);
    failed_starts();
    return 0;
}
"""
with tempfile.TemporaryDirectory() as temp:
    src = Path(temp) / "test.c"
    exe = Path(temp) / ("scan.exe" if os.name == "nt" else "scan")
    src.write_text(fixture + functions + checks, encoding="utf-8")
    subprocess.run([os.environ.get("HOST_CC", "cc"), "-std=c11", "-Wall", "-Wextra",
                    "-Werror", "-Wno-unused-parameter", str(src), "-o", str(exe)], check=True)
    subprocess.run([str(exe)], check=True)
print("GridRoll: both wake orders, bounded retries, 5% scan, slot recovery and 50 reconnect cycles passed")
