#!/usr/bin/env python3
"""Stage the one SWD test image. Never upload the build tree or an updater UF2."""
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess

from intelhex import IntelHex


SOURCE = Path("artifacts")
OUT = Path("factory-package")
IMAGE = "GridRoll-first-flash.hex"
LICENSES = (
    "Adafruit-Bootloader-MIT.txt",
    "Nordic-S140-6.1.1.txt",
    "Nordic-nrfx.txt",
    "TinyUSB-MIT.txt",
    "UF2-MIT.txt",
)


def verify_image(path):
    # build_bootloader.py has already checked MBR, SoftDevice and the reserved ranges.
    image = IntelHex(str(path))
    expected = {0x10001014: 0xF4000, 0x10001018: 0xFE000, 0x10001304: 5}
    uicr = {base + i for base in expected for i in range(4)}
    if {a for a in image.addresses() if a >= 0xFE000} != uicr:
        raise ValueError("Unexpected writes above the bootloader or missing UICR data")
    for addr, value in expected.items():
        if int.from_bytes(image.tobinstr(start=addr, size=4), "little") != value:
            raise ValueError(f"Unexpected UICR at {addr:#x}")
    boot = image.tobinstr(start=0xF4000, end=0xFDFFF)
    for marker in (b"GRIDROLL", b"Board-ID: nRF52840-GridRoll-E73-v1",
                   b"https://github.com/PandaKBLab/GridRoll-zmk-config"):
        if marker not in boot:
            raise ValueError(f"Missing GridRoll bootloader marker {marker!r}")


def main():
    verify_image(SOURCE / IMAGE)
    # A fresh directory plus an explicit file list excludes other boards and logs.
    OUT.mkdir()
    (OUT / "SWD-ONLY").mkdir()
    (OUT / "licenses").mkdir()
    files = {
        f"SWD-ONLY/{IMAGE}": SOURCE / IMAGE,
        "READ-ME-FIRST.txt": Path("bootloader/FACTORY.txt"),
        "THIRD_PARTY_NOTICES.md": SOURCE / "THIRD_PARTY_NOTICES.md",
        "licenses/PandaKB-GridRoll-MIT.txt": Path("LICENSE"),
    }
    for name in LICENSES:
        files[f"licenses/{name}"] = SOURCE / "licenses" / name
    for name, src in files.items():
        shutil.copyfile(src, OUT / name)
    info = {
        "source": "https://github.com/PandaKBLab/GridRoll-zmk-config/commit/" + os.environ["GITHUB_SHA"],
        "run": os.environ["GITHUB_RUN_ID"],
        "upstream": json.loads(Path("bootloader/upstream.json").read_text()),
        "compiler": subprocess.check_output(["arm-none-eabi-gcc", "--version"], text=True).splitlines()[0],
        "hardware_tested": False,
    }
    (OUT / "build.json").write_text(json.dumps(info, indent=2) + "\n")
    with (OUT / "SHA256SUMS.txt").open("w") as sums:
        for name in [*files, "build.json"]:
            line = f"{sha256((OUT / name).read_bytes()).hexdigest()}  {name}"
            print(line)
            print(line, file=sums)


if __name__ == "__main__":
    main()
