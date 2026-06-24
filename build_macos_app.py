#!/usr/bin/env python3
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
DEFAULT_SOURCE = ROOT / "cookie_receiver.py"
DEFAULT_APP_NAME = "cookie_receiver"
DEFAULT_ICON = ROOT / "cookie_receiver.icns"
DEFAULT_ICONSET = ROOT / "cookie_receiver.iconset"
DEFAULT_DIST = ROOT / "dist"
DEFAULT_BUILD = ROOT / "build"
DEFAULT_SPEC = ROOT / f"{DEFAULT_APP_NAME}.spec"


def check_pyinstaller():
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        raise RuntimeError(
            "PyInstaller is not installed. Install it with: python3 -m pip install pyinstaller"
        )


def check_iconutil():
    if shutil.which("iconutil") is None:
        raise RuntimeError(
            "iconutil is required to generate a macOS .icns icon. Run this on macOS with iconutil installed."
        )


def generate_icon(icon_path, iconset_path):
    if icon_path.exists():
        return

    if iconset_path.exists():
        shutil.rmtree(iconset_path)
    iconset_path.mkdir(parents=True, exist_ok=True)

    def draw_cookie(size):
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        cookie_color = (223, 169, 103, 255)
        edge_color = (194, 137, 60, 255)
        chip_color = (72, 41, 20, 255)

        draw.ellipse((0, 0, size, size), fill=cookie_color, outline=edge_color)

        chips = [
            (0.30, 0.20, 0.08),
            (0.60, 0.18, 0.10),
            (0.80, 0.48, 0.08),
            (0.55, 0.72, 0.09),
            (0.20, 0.65, 0.07),
            (0.40, 0.40, 0.07),
        ]
        for cx, cy, cr in chips:
            r = max(1, int(size * cr))
            x = int(size * cx)
            y = int(size * cy)
            draw.ellipse((x - r, y - r, x + r, y + r), fill=chip_color)

        return img

    sizes = [16, 32, 64, 128, 256, 512]
    for size in sizes:
        img = draw_cookie(size)
        img.save(iconset_path / f"icon_{size}x{size}.png")

        img2x = draw_cookie(size * 2)
        img2x.save(iconset_path / f"icon_{size}x{size}@2x.png")

    subprocess.run(["iconutil", "-c", "icns", "-o", str(icon_path), str(iconset_path)], check=True)
    shutil.rmtree(iconset_path)
    print(f"✓ Created icon: {icon_path}")


def clean(paths):
    for path in paths:
        if path.exists():
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()
    print("✓ Cleaned previous build artifacts")


def build_app(source, app_name, dist_path, build_path, windowed=True):
    cmd = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--name",
        app_name,
        "--distpath",
        str(dist_path),
        "--workpath",
        str(build_path),
        "--clean",
    ]

    if windowed:
        cmd.append("--windowed")

    if DEFAULT_ICON.exists():
        cmd.extend(["--icon", str(DEFAULT_ICON)])

    cmd.append(str(source))

    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"\n✓ Build complete: {dist_path / f'{app_name}.app'}")
    print("Use `open dist/{0}.app` to launch the app.".format(app_name))


def main():
    parser = argparse.ArgumentParser(description="Build a macOS .app bundle for cookie_receiver_gui")
    parser.add_argument("--source", default=str(DEFAULT_SOURCE), help="Path to the Python source script")
    parser.add_argument("--name", default=DEFAULT_APP_NAME, help="App bundle name")
    parser.add_argument("--dist", default=str(DEFAULT_DIST), help="Output dist directory")
    parser.add_argument("--build", default=str(DEFAULT_BUILD), help="PyInstaller work directory")
    parser.add_argument("--no-clean", action="store_true", help="Keep previous build artifacts")
    parser.add_argument("--no-windowed", action="store_true", help="Build with a console window instead of windowed mode")
    args = parser.parse_args()

    source = Path(args.source)
    if not source.exists():
        raise FileNotFoundError(f"Source script not found: {source}")

    dist_path = Path(args.dist)
    build_path = Path(args.build)
    spec_path = ROOT / f"{args.name}.spec"

    check_pyinstaller()
    check_iconutil()
    generate_icon(DEFAULT_ICON, DEFAULT_ICONSET)

    if not args.no_clean:
        clean([dist_path, build_path, spec_path])

    build_app(source, args.name, dist_path, build_path, windowed=not args.no_windowed)


if __name__ == "__main__":
    main()
