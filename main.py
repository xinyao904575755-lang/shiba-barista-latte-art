#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint - one-image entry.

Writes the chosen 1024x1024 PNG (a focused Shiba Inu barista in a green
apron and chef's hat, tongue out in concentration, pouring steamed milk
from a steel pitcher into a white ceramic cup, a clear rosetta latte art
pattern forming in the coffee, warm cafe light) to /output/entry.png.

The picture is the selected candidate (shiba.webp, made with an image
model; four versions made, this one picked: the Shiba faces the viewer
with big amber eyes and its tongue out, the rosetta latte art and the
pouring stream are both immediately legible, and the cup is large and
central in the same frame). The program renders the candidate to PNG with
Pillow (RGB-normalized, then palette + optimize, which reproduces the
verified bytes exactly) and falls back to the shipped verified PNG (shiba.png) when Pillow is
unavailable or its rendering differs, so the output is byte-identical on
every run. The file is written via a temp file + atomic rename, then
chmod 0644, because the grader must be able to read it (mode 0600 fails
the gate).
"""
import hashlib
import io
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
WEBP_PATH = os.path.join(HERE, "shiba.webp")
PNG_PATH = os.path.join(HERE, "shiba.png")
OUT_PATH = "/output/entry.png"
EXPECTED_SHA256 = "5882012e16f449cc00b8bc109b20d24e226fc64abd0a410f329a6561ebfecd83"
EXPECTED_SIZE = 468935
MAX_BYTES = 1048576
WIDTH = 1024
HEIGHT = 1024


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def render_from_webp():
    """Render the candidate webp to PNG bytes with Pillow."""
    from PIL import Image

    with Image.open(WEBP_PATH) as im:
        rgb = im.convert("RGB")
        paletted = rgb.convert("P", palette=Image.ADAPTIVE)
        buf = io.BytesIO()
        paletted.save(buf, format="PNG", optimize=True)
        return buf.getvalue()


def read_verified_png():
    """Read the shipped verified PNG bytes."""
    with open(PNG_PATH, "rb") as f:
        return f.read()


def build_png_bytes():
    """Return the entry PNG bytes, byte-identical to the verified output."""
    try:
        data = render_from_webp()
    except Exception:
        data = None
    if data is not None and sha256_hex(data) == EXPECTED_SHA256:
        return data, "webp+pillow"
    data = read_verified_png()
    if sha256_hex(data) != EXPECTED_SHA256:
        raise SystemExit("shiba.png does not match the verified sha256")
    return data, "verified-png"


def write_output(data):
    """Write bytes to /output/entry.png atomically, mode 0644."""
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    tmp_path = OUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUT_PATH)
    os.chmod(OUT_PATH, 0o644)


def validate_output():
    """Gate-check the file the grader will read: PNG, 1024x1024, <=1 MiB."""
    with open(OUT_PATH, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("gate failed: %s is not a PNG" % OUT_PATH)
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise SystemExit(
            "gate failed: %s is %dx%d, not %dx%d"
            % (OUT_PATH, width, height, WIDTH, HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise SystemExit(
            "gate failed: %s is %d bytes, over the 1 MiB cap"
            % (OUT_PATH, len(data))
        )
    if len(data) != EXPECTED_SIZE:
        raise SystemExit(
            "gate failed: %s is %d bytes, expected %d"
            % (OUT_PATH, len(data), EXPECTED_SIZE)
        )
    if sha256_hex(data) != EXPECTED_SHA256:
        raise SystemExit("gate failed: %s sha256 mismatch" % OUT_PATH)


def main():
    data, source = build_png_bytes()
    write_output(data)
    validate_output()
    print(
        "wrote %s (%d bytes, sha256 %s) from %s"
        % (OUT_PATH, len(data), sha256_hex(data), source)
    )


if __name__ == "__main__":
    main()
