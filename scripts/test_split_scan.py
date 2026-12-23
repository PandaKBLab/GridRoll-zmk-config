#!/usr/bin/env python3
"""Run the pinned split scanner with a fake controller, independent of a BLE radio."""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument("--source", required=True, type=Path)
source = parser.parse_args().source.read_text(encoding="utf-8")


def function(signature):
    begin = source.index(signature + " {")
    return source[begin:source.index("\n}", begin) + 2]


# Exercise the code that will actually be compiled, including slot cleanup.
functions = "\n".join(function(signature) for signature in (
    "static int stop_scanning(void)",
    "static bool split_central_eir_found(const bt_addr_le_t *addr)",
    "static int start_scanning(void)",
    "static void split_central_disconnected(struct bt_conn *conn, uint8_t reason)",
))

fixture = r"""
#include <assert.h>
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
struct peripheral_slot { struct bt_conn *conn; };
static struct peripheral_slot peripherals[1];
static struct bt_conn left, host;
static bool is_enabled, is_scanning, reserved;
static int starts, stops, start_error, stop_error, create_error;
static int start_scanning(void);
static void split_central_device_found(void) {}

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
    reserved = true;
    return 0;
}
static int release_peripheral_slot(int i) {
    assert(i == 0 && reserved);
    peripherals[i].conn = NULL;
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
print("GridRoll split scan: 5% passive scan, slot recovery and 50 reconnect cycles passed")
