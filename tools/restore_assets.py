#!/usr/bin/env python3
"""Restore binary assets that were uploaded as base64 text (*.b64).

Each ``name.ext.b64`` file is decoded back to ``name.ext`` and the .b64
file is removed. Safe to run repeatedly: with no .b64 files it is a no-op.
"""
import base64
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    restored = 0
    for b64_path in sorted(ROOT.rglob("*.b64")):
        if ".git" in b64_path.parts:
            continue
        target = b64_path.with_name(b64_path.name[: -len(".b64")])
        data = base64.b64decode(b64_path.read_text(encoding="ascii"), validate=False)
        if not data:
            print(f"ERROR: {b64_path} decoded to empty data", file=sys.stderr)
            return 1
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        b64_path.unlink()
        restored += 1
        print(f"restored {target.relative_to(ROOT)} ({len(data)} bytes)")
    print(f"done: {restored} file(s) restored")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
