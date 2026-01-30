#!/usr/bin/env python3
"""Converts IEEE-754 hex representation to decimal and back."""

import json
import struct
import sys


def hex_to_float_single(hex_val: int) -> float:
    """Convert 32-bit hex to single-precision float."""
    return struct.unpack(">f", struct.pack(">I", hex_val & 0xFFFFFFFF))[0]


def hex_to_float_double(hex_val: int) -> float:
    """Convert 64-bit hex to double-precision float."""
    return struct.unpack(">d", struct.pack(">Q", hex_val))[0]


def float_to_hex_single(fp_val: float) -> str:
    """Convert float to single-precision IEEE-754 hex."""
    packed = struct.pack(">f", fp_val)
    return f"0x{struct.unpack('>I', packed)[0]:08x}"


def float_to_hex_double(fp_val: float) -> str:
    """Convert float to double-precision IEEE-754 hex."""
    packed = struct.pack(">d", fp_val)
    return f"0x{struct.unpack('>Q', packed)[0]:016x}"


def make_item(uid: str, arg: str, title: str, subtitle: str) -> dict:
    """Generate an Alfred JSON item."""
    return {
        "uid": uid,
        "title": title,
        "subtitle": subtitle,
        "arg": arg,
        "text": {"copy": arg, "largetype": arg},
    }


def main():
    if len(sys.argv) != 2:
        print(json.dumps({"items": []}))
        sys.exit(0)

    input_str = sys.argv[1].strip()
    items = []

    if input_str.lower().startswith("0x"):
        try:
            hex_val = int(input_str, 16)
        except ValueError:
            items.append(
                make_item(
                    "error", "", f"Invalid hex: {input_str}", "Enter a valid hex value"
                )
            )
            print(json.dumps({"items": items}))
            sys.exit(0)

        if hex_val > 0xFFFFFFFF:
            fp_val = hex_to_float_double(hex_val)
            items.append(
                make_item(
                    "dbl", str(fp_val), f"Double: {fp_val}", "Double-Precision (64-bit)"
                )
            )
        else:
            fp_val = hex_to_float_single(hex_val)
            items.append(
                make_item(
                    "sgl", str(fp_val), f"Single: {fp_val}", "Single-Precision (32-bit)"
                )
            )
    else:
        try:
            fp_val = float(input_str)
        except ValueError:
            items.append(
                make_item(
                    "error", "", f"Invalid number: {input_str}", "Enter a valid number"
                )
            )
            print(json.dumps({"items": items}))
            sys.exit(0)

        hex_dbl = float_to_hex_double(fp_val)
        items.append(
            make_item("dbl", hex_dbl, f"Double: {hex_dbl}", "Double-Precision (64-bit)")
        )

        hex_sgl = float_to_hex_single(fp_val)
        items.append(
            make_item("sgl", hex_sgl, f"Single: {hex_sgl}", "Single-Precision (32-bit)")
        )

    print(json.dumps({"items": items}))


if __name__ == "__main__":
    main()
