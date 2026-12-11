"""Regenera los iconos de Emdium a partir de assets/icon/emdium.svg.

Necesita Pillow y Microsoft Edge (para rasterizar el SVG). Produce:
emdium.png (1024), emdium.ico, emdium.res (icono del ejecutable) y
emdium-64.rgba / emdium-256.rgba (icono de ventana y barra de tareas).

Uso: python scripts/generate-icon.py
"""
import io
import pathlib
import struct
import subprocess
import tempfile

from PIL import Image

ICON = pathlib.Path(__file__).resolve().parent.parent / "assets" / "icon"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]


def rasterize():
    with tempfile.TemporaryDirectory() as tmp:
        out = pathlib.Path(tmp) / "shot.png"
        subprocess.run(
            [EDGE, "--headless", "--disable-gpu", "--hide-scrollbars",
             f"--user-data-dir={tmp}\\perfil", "--default-background-color=00000000",
             "--window-size=1024,1024", f"--screenshot={out}",
             (ICON / "emdium.svg").as_uri()],
            check=True, capture_output=True, timeout=120,
        )
        return Image.open(out).convert("RGBA").copy()


def entry(kind, name, data):
    header = struct.pack("<IIHHHHIHHII", len(data), 32, 0xFFFF, kind, 0xFFFF, name,
                         0, 0x1010, 0x0409, 0, 0)
    return header + data + b"\0" * (-len(data) % 4)


def resource_file(ico):
    """Archivo .res que `link.exe` incrusta: sin compilador de recursos."""
    count = struct.unpack_from("<H", ico, 4)[0]
    res = struct.pack("<IIHHHHIHHII", 0, 32, 0xFFFF, 0, 0xFFFF, 0, 0, 0, 0, 0, 0)
    group = struct.pack("<HHH", 0, 1, count)
    for index in range(count):
        w, h, colors, zero, planes, bits, size, offset = struct.unpack_from(
            "<BBBBHHII", ico, 6 + 16 * index)
        res += entry(3, index + 1, ico[offset:offset + size])
        group += struct.pack("<BBBBHHIH", w, h, colors, zero, planes, bits, size, index + 1)
    return res + entry(14, 1, group)


def main():
    master = rasterize()
    assert master.size == (1024, 1024) and master.getpixel((0, 0))[3] == 0
    master.save(ICON / "emdium.png", optimize=True)
    scaled = {n: master.resize((n, n), Image.LANCZOS) for n in SIZES}
    buffer = io.BytesIO()
    scaled[256].save(buffer, "ICO", sizes=[(n, n) for n in SIZES],
                     append_images=[scaled[n] for n in SIZES[:-1]])
    ico = buffer.getvalue()
    (ICON / "emdium.ico").write_bytes(ico)
    (ICON / "emdium.res").write_bytes(resource_file(ico))
    for n in (64, 256):
        (ICON / f"emdium-{n}.rgba").write_bytes(scaled[n].tobytes())


if __name__ == "__main__":
    main()
