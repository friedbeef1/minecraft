#!/usr/bin/env python3
"""Restore the splash WebP assets from their base64 text copies."""
import base64
import hashlib
import pathlib

EXPECTED = {
    "splash-landscape.webp": "17af9abf9404955ffd9a9e6cc0a8a0cfb5cf9b7ed866a3394bd8a981e2ec92d9",
    "splash-portrait.webp": "aa6ad8849b282591726a5334bef4e11bb7de724cc8cc73178ba646e2d6327693",
}

here = pathlib.Path(__file__).parent
for name, want in EXPECTED.items():
    data = base64.b64decode((here / "assets" / (name + ".b64")).read_text())
    got = hashlib.sha256(data).hexdigest()
    assert got == want, f"{name}: sha256 {got} != {want}"
    (here / "assets" / name).write_bytes(data)
    print(f"restored assets/{name} ({len(data)} bytes, sha256 ok)")
