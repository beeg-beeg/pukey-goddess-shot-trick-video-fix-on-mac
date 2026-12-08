#!/usr/bin/env python3
"""Create the tested Pukey Goddess Shot Trick Wine decoder from build 41073."""

import argparse
import hashlib
from pathlib import Path


STOCK_SHA256 = "3e3111eff789e5c9aea2b84e896781aa73010c0ac85ad78da47ebfdc2a317fff"
PATCHED_SHA256 = "39c01ef5a5b2d8eda586b083e975a41d9a3631f9e184ff78ccb2ea4470736030"

PATCHES = (
    (0x19CCC, 0x75, 0xEB),  # Expose NV12 in the decoder's output format list.
    (0x18E4B, 0x01, 0x00),  # MF_SA_D3D_AWARE = false.
    (0x18E6C, 0x01, 0x00),  # MF_SA_D3D11_AWARE = false.
    (0x18B9B, 0x0F, 0x00),  # Clear the H.264 output plane alignment mask.
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path, help="stock x86-64 winegstreamer.dll")
    parser.add_argument("output", type=Path, help="new file for the patched DLL")
    args = parser.parse_args()

    try:
        data = bytearray(args.original.read_bytes())
        if hashlib.sha256(data).hexdigest() != STOCK_SHA256:
            parser.error("input is not the supported stock CrossOver Preview 41073 DLL")

        for offset, expected, replacement in PATCHES:
            if data[offset] != expected:
                parser.error(f"unexpected original byte at {offset:#x}")
            data[offset] = replacement

        if hashlib.sha256(data).hexdigest() != PATCHED_SHA256:
            parser.error("patched DLL checksum mismatch")

        with args.output.open("xb") as file:
            file.write(data)
    except OSError as error:
        parser.error(str(error))

    print(f"{PATCHED_SHA256}  {args.output}")


if __name__ == "__main__":
    main()
