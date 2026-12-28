import struct, zlib
from pathlib import Path
W = H = 512
rows = []
for y in range(H):
    row = bytearray([0])
    for x in range(W):
        r = int(10 + 40 * x / W); g = int(90 + 70 * y / H); b = 255
        def near_line(x1, y1, x2, y2):
            dx, dy = x2 - x1, y2 - y1
            t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy)))
            px, py = x1 + t * dx, y1 + t * dy
            return (x - px) ** 2 + (y - py) ** 2 < 26 ** 2
        if near_line(110,150,175,365) or near_line(175,365,256,205) or near_line(256,205,337,365) or near_line(337,365,402,150):
            r, g, b = 255, 255, 255
        row += bytes([r, g, b, 255])
    rows.append(bytes(row))
raw = b"".join(rows)
def chunk(tag, data):
    return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = b"\x89PNG\r\n\x1a\n"
png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
png += chunk(b"IDAT", zlib.compress(raw, 9))
png += chunk(b"IEND", b"")
Path("CydiaIcon.png").write_bytes(png)
