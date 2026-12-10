#!/usr/bin/env python3
"""Regenerate the Laiyu-branded icon set from Laiyu's icon PNGs.

The fork's icons are Laiyu's, not Pinky's: every raster icon below is
resized from the Laiyu icon (512 px) or logo master (1600 px), the .icns
follows the same element list mygo's pngToICNS writes, and the tray
templates are the white mark of the icon (the L, its smile and the play
triangle) as a black silhouette on transparency.

Usage:
  scripts/laiyu-icons.py [--icon ICON512] [--master LOGO1600] [--root REPO]

Defaults: --icon and --master point at the Laiyu repo's icon files,
--root is the pinky checkout this script lives in.
"""
import argparse
import io
import struct
import sys
from pathlib import Path

from PIL import Image


# The Laiyu mark, redrawn on a 32-point grid from the icon's measurements
# (orange field #FF7051, white L with its smile, white play triangle).
# The client's sidebar shows the real PNG (assets.Icon256), not this; the
# SVG is the scalable source for Linux icon themes and the brand files.
LAIYU_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="{w}" height="{h}"><title>来娱手机</title><rect width="32" height="32" rx="6" fill="#FF7051"/><path fill="#FFFFFF" d="M7.4 6.0 L13.5 6.0 L12.7 17.0 C15.5 19.6 21.5 20.2 26.0 19.2 C26.9 19.0 27.0 20.0 26.3 21.2 C25.2 22.8 23.0 23.8 19.5 24.3 C14.0 25.0 8.5 24.9 5.6 24.2 L5.0 24.0 Z"/><path fill="#FFFFFF" d="M5.0 25.2 Q14 28.6 23.0 25.2 Q14 27.4 5.0 25.2 Z"/><path fill="#FFFFFF" stroke="#FFFFFF" stroke-width="1.4" stroke-linejoin="round" d="M18.4 9.9 L22.3 11.3 L18.4 14.2 Z"/></svg>
"""

# The same mark as a macOS menu bar template: black and alpha only, the
# system tints it.
LAIYU_TEMPLATE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="{w}" height="{h}"><title>来娱手机 menu bar</title><path fill="#000" d="M7.4 6.0 L13.5 6.0 L12.7 17.0 C15.5 19.6 21.5 20.2 26.0 19.2 C26.9 19.0 27.0 20.0 26.3 21.2 C25.2 22.8 23.0 23.8 19.5 24.3 C14.0 25.0 8.5 24.9 5.6 24.2 L5.0 24.0 Z"/><path fill="#000" d="M5.0 25.2 Q14 28.6 23.0 25.2 Q14 27.4 5.0 25.2 Z"/><path fill="#000" stroke="#000" stroke-width="1.4" stroke-linejoin="round" d="M18.4 9.9 L22.3 11.3 L18.4 14.2 Z"/></svg>
"""

HICOLOR_SIZES = [16, 24, 32, 48, 64, 128, 256, 512]
ICO_SIZES = [16, 24, 32, 48, 64, 128, 256]
# (icns element, pixels), as mygo's pngToICNS writes them.
ICNS_ENTRIES = [("ic11", 32), ("ic12", 64), ("ic07", 128), ("ic13", 256),
                ("ic08", 256), ("ic14", 512), ("ic09", 512), ("ic10", 1024)]


def png_bytes(img):
    buf = io.BytesIO()
    img.save(buf, "PNG")
    return buf.getvalue()


def resized(src, size):
    if src.size == (size, size):
        return src
    return src.resize((size, size), Image.LANCZOS)


def write_icns(src1024, path):
    body = io.BytesIO()
    for kind, size in ICNS_ENTRIES:
        data = png_bytes(resized(src1024, size))
        body.write(kind.encode("ascii"))
        body.write(struct.pack(">I", len(data) + 8))
        body.write(data)
    out = io.BytesIO()
    out.write(b"icns")
    out.write(struct.pack(">I", body.tell() + 8))
    out.write(body.getvalue())
    path.write_bytes(out.getvalue())


def write_ico(src, path, sizes):
    """A .ico of PNG-compressed frames, one per size (Vista and later)."""
    frames = []
    for s in sizes:
        frames.append((s, png_bytes(resized(src, s))))
    header = struct.pack("<HHH", 0, 1, len(frames))
    entries = bytearray()
    data = bytearray()
    offset = 6 + 16 * len(frames)
    for size, blob in frames:
        entries += struct.pack("<BBBBHHII", size % 256, size % 256, 0, 0, 1, 32,
                               len(blob), offset)
        data += blob
        offset += len(blob)
    path.write_bytes(header + bytes(entries) + bytes(data))


def inside_squircle(x, y, size, radius):
    """True when (x, y) is inside the rounded square of the icon."""
    if radius <= x < size - radius or radius <= y < size - radius:
        return True
    cx = min(max(x, radius), size - 1 - radius)
    cy = min(max(y, radius), size - 1 - radius)
    return (x - cx) ** 2 + (y - cy) ** 2 <= radius * radius


def template_png(src512, size):
    """Black silhouette of the icon's white mark, on transparency."""
    w, h = src512.size
    radius = int(round(w * 95 / 512))  # the icon's corner radius
    mask = Image.new("L", (w, h), 0)
    px = mask.load()
    sp = src512.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = sp[x, y]
            if a > 200 and r > 235 and g > 235 and b > 235 and inside_squircle(x, y, w, radius):
                px[x, y] = 255
    small = mask.resize((size, size), Image.LANCZOS)
    # Sharpen the downscaled mask back to a silhouette.
    small = small.point(lambda v: 255 if v > 128 else 0)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    black = Image.new("RGBA", (size, size), (0, 0, 0, 255))
    out.paste(black, (0, 0), small)
    return out


def write_svg(path, template, size):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(template.format(w=size, h=size), encoding="utf-8")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--icon", default="/home/hatch/workspace/.laiyu-work/cloudphone-feature/repo/src-tauri/icons/icon.png")
    ap.add_argument("--master", default="/home/hatch/workspace/.laiyu-work/cloudphone-feature/repo/brand/logo-master.png")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = ap.parse_args(argv)
    root = Path(args.root)
    icon512 = Image.open(args.icon).convert("RGBA")
    master = Image.open(args.master).convert("RGBA")
    if icon512.size != (512, 512):
        ap.error(f"{args.icon} is {icon512.size}, want 512x512")
    icon1024 = resized(master, 1024)

    def png(path, img):
        path.parent.mkdir(parents=True, exist_ok=True)
        img.save(path, "PNG")

    # hicolor PNGs, in the client and in the brand export tree.
    for base in ("assets/icon/hicolor", "brand/export/linux/hicolor"):
        for s in HICOLOR_SIZES:
            png(root / base / f"{s}x{s}/apps/pinky.png", resized(icon512, s))

    # The 1024 px masters mygo build turns into the Windows/Linux icons.
    png(root / "assets/icon/pinky-macos-1024.png", icon1024)
    png(root / "assets/icon/pinky-ios-1024.png", icon1024)

    # Windows icons and the favicon.
    write_ico(icon512, root / "assets/icon/pinky.ico", ICO_SIZES)
    write_ico(icon512, root / "brand/export/pinky.ico", ICO_SIZES)
    write_ico(icon512, root / "brand/export/favicon.ico", [16, 32])

    # macOS icons.
    write_icns(icon1024, root / "assets/icon/Pinky.icns")
    write_icns(icon1024, root / "brand/export/Pinky.icns")
    iconset = root / "brand/export/Pinky.iconset"
    for name, size in [("icon_16x16.png", 16), ("icon_16x16@2x.png", 32),
                       ("icon_32x32.png", 32), ("icon_32x32@2x.png", 64),
                       ("icon_128x128.png", 128), ("icon_128x128@2x.png", 256),
                       ("icon_256x256.png", 256), ("icon_256x256@2x.png", 512),
                       ("icon_512x512.png", 512), ("icon_512x512@2x.png", 1024)]:
        png(iconset / name, resized(icon1024, size))

    # Apple touch icon (180 px, opaque).
    png(root / "brand/export/apple-touch-icon.png", resized(icon512, 180).convert("RGB"))

    # Menu bar templates, 18 pt and 36 px.
    for base in ("assets/tray", "brand/export/menubar"):
        png(root / base / "pinkyTemplate.png", template_png(icon512, 18))
        png(root / base / "pinkyTemplate@2x.png", template_png(icon512, 36))
    write_svg(root / "assets/tray/pinkyTemplate.svg", LAIYU_TEMPLATE_SVG, 18)
    write_svg(root / "brand/export/menubar/pinkyTemplate.svg", LAIYU_TEMPLATE_SVG, 18)

    # SVG sources of the mark.
    for path, size in [
            ("assets/svg/pinky-16.svg", 16),
            ("assets/svg/pinky-icon-1024.svg", 1024),
            ("assets/svg/pinky-macos-1024.svg", 1024),
            ("assets/svg/pinky-windows-256.svg", 256),
            ("assets/svg/pinky-linux-128.svg", 128),
            ("assets/svg/pinky-menubar-template.svg", 18),
            ("assets/icon/hicolor/scalable/apps/pinky.svg", 128),
            ("brand/pinky-16.svg", 16),
            ("brand/pinky-32.svg", 32),
            ("brand/pinky-icon-1024.svg", 1024),
            ("brand/pinky-macos-1024.svg", 1024),
            ("brand/pinky-windows-256.svg", 256),
            ("brand/pinky-linux-128.svg", 128),
            ("brand/pinky-menubar-template.svg", 18),
            ("brand/export/linux/hicolor/scalable/apps/pinky.svg", 128)]:
        template = LAIYU_TEMPLATE_SVG if "menubar-template" in path else LAIYU_SVG
        write_svg(root / path, template, size)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
