#!/usr/bin/env python3
"""Create the Pukey Goddess Shot Trick video fix for CrossOver Preview 41073."""

import argparse
import hashlib
from pathlib import Path


ROSETTA_PATCHES = (
    (0x19CCC, b"\x75", b"\xeb"),  # Expose NV12 as a decoder output format.
    (0x18E4B, b"\x01", b"\x00"),  # MF_SA_D3D_AWARE = false.
    (0x18E6C, b"\x01", b"\x00"),  # MF_SA_D3D11_AWARE = false.
    (0x18B9B, b"\x0f", b"\x00"),  # Clear the H.264 output plane alignment mask.
)

# Each pair applies the same change to the ARM64 and ARM64EC code in the FEX DLL.
FEX_INSTRUCTIONS = (
    (0x278C0, 0x35000340, 0x1400001A),  # Expose NV12.
    (0x5DA2C, 0x35000380, 0x1400001C),
    (0x26B24, 0x52800022, 0x52800002),  # Clear MF_SA_D3D_AWARE.
    (0x5C95C, 0x52800022, 0x52800002),
    (0x26B44, 0x52800022, 0x52800002),  # Clear MF_SA_D3D11_AWARE.
    (0x5C98C, 0x52800022, 0x52800002),
    (0x26884, 0x528001E8, 0x52800008),  # Clear the H.264 plane alignment mask.
    (0x5C638, 0x528001E8, 0x52800008),
)
FEX_PATCHES = tuple(
    (offset, original.to_bytes(4, "little"), patched.to_bytes(4, "little"))
    for offset, original, patched in FEX_INSTRUCTIONS
)

BUILDS = {
    "13034832af120cfa0a6d775ea7b77a8777e4de548ac4a391470830e4e29ad75f": (
        "FEX",
        "709ff0b9ef5820a71534c2c34dc5c16d492d753e6864098dc0e7f0c340e4e2b3",
        FEX_PATCHES,
    ),
    "3e3111eff789e5c9aea2b84e896781aa73010c0ac85ad78da47ebfdc2a317fff": (
        "Rosetta",
        "39c01ef5a5b2d8eda586b083e975a41d9a3631f9e184ff78ccb2ea4470736030",
        ROSETTA_PATCHES,
    ),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path, help="stock FEX or Rosetta winegstreamer.dll")
    parser.add_argument("output", type=Path, help="new file for the patched DLL")
    args = parser.parse_args()

    try:
        data = bytearray(args.original.read_bytes())
        build = BUILDS.get(hashlib.sha256(data).hexdigest())
        if build is None:
            parser.error("input is not a supported stock CrossOver Preview 41073 DLL")

        runner, patched_sha256, patches = build
        for offset, expected, replacement in patches:
            end = offset + len(expected)
            if data[offset:end] != expected:
                parser.error(f"unexpected original bytes at {offset:#x}")
            data[offset:end] = replacement

        if hashlib.sha256(data).hexdigest() != patched_sha256:
            parser.error("patched DLL checksum mismatch")

        with args.output.open("xb") as file:
            file.write(data)
    except OSError as error:
        parser.error(str(error))

    print(f"{runner}: {patched_sha256}  {args.output}")


if __name__ == "__main__":
    main()
