"""Deterministic RGBA pixel-grid canvas, ASCII matrix stamping, RLE crispEdges SVG, and PNG writer."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, Mapping
from PIL import Image

RGBA = tuple[int, int, int, int]

TRANSPARENT: RGBA = (0, 0, 0, 0)

BAYER_2X2 = (
    (0, 2),
    (3, 1),
)


def parse_color(color: str | RGBA) -> RGBA:
    """Convert `#rgb`, `#rrggbb`, `#rrggbbaa`, or RGBA tuple into an 8-bit RGBA tuple."""
    if isinstance(color, tuple):
        if len(color) == 3:
            return (color[0], color[1], color[2], 255)
        return color
    s = color.strip()
    if s.startswith("#"):
        h = s[1:]
        if len(h) == 3:
            return (int(h[0] * 2, 16), int(h[1] * 2, 16), int(h[2] * 2, 16), 255)
        if len(h) == 6:
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
        if len(h) == 8:
            return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16))
    raise ValueError(f"Unsupported color: {color!r}")


def hex_of(rgba: RGBA) -> str:
    """Format opaque or translucent RGBA as CSS hex."""
    r, g, b, a = rgba
    if a == 255:
        return f"#{r:02x}{g:02x}{b:02x}"
    return f"#{r:02x}{g:02x}{b:02x}{a:02x}"


def alpha_blend(dst: RGBA, src: RGBA) -> RGBA:
    """Porter-Duff source-over integer blend."""
    sa = src[3] / 255.0
    if sa <= 0.0:
        return dst
    if sa >= 1.0 or dst[3] == 0:
        return src
    da = dst[3] / 255.0
    out_a = sa + da * (1.0 - sa)
    if out_a <= 0.0:
        return TRANSPARENT
    r = round((src[0] * sa + dst[0] * da * (1.0 - sa)) / out_a)
    g = round((src[1] * sa + dst[1] * da * (1.0 - sa)) / out_a)
    b = round((src[2] * sa + dst[2] * da * (1.0 - sa)) / out_a)
    return (r, g, b, round(out_a * 255))


class PixelCanvas:
    """Integer pixel grid backed by a 2D list of RGBA tuples."""

    def __init__(self, width: int, height: int, fill: str | RGBA = TRANSPARENT) -> None:
        self.width = width
        self.height = height
        bg = parse_color(fill)
        self.grid: list[list[RGBA]] = [[bg for _ in range(width)] for _ in range(height)]

    def clone(self) -> PixelCanvas:
        out = PixelCanvas(self.width, self.height)
        out.grid = [row[:] for row in self.grid]
        return out

    def in_bounds(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def get(self, x: int, y: int) -> RGBA:
        if not self.in_bounds(x, y):
            return TRANSPARENT
        return self.grid[y][x]

    def px(self, x: int, y: int, color: str | RGBA, blend: bool = False) -> None:
        if not self.in_bounds(x, y):
            return
        rgba = parse_color(color)
        if blend:
            self.grid[y][x] = alpha_blend(self.grid[y][x], rgba)
        else:
            self.grid[y][x] = rgba

    def hline(self, x: int, y: int, length: int, color: str | RGBA, blend: bool = False) -> None:
        for i in range(length):
            self.px(x + i, y, color, blend=blend)

    def vline(self, x: int, y: int, length: int, color: str | RGBA, blend: bool = False) -> None:
        for i in range(length):
            self.px(x, y + i, color, blend=blend)

    def rect(self, x: int, y: int, w: int, h: int, color: str | RGBA, fill: bool = True, blend: bool = False) -> None:
        if w <= 0 or h <= 0:
            return
        if fill:
            for yy in range(y, y + h):
                for xx in range(x, x + w):
                    self.px(xx, yy, color, blend=blend)
        else:
            self.hline(x, y, w, color, blend=blend)
            self.hline(x, y + h - 1, w, color, blend=blend)
            self.vline(x, y, h, color, blend=blend)
            self.vline(x + w - 1, y, h, color, blend=blend)

    def dither_rect(
        self,
        x: int,
        y: int,
        w: int,
        h: int,
        color_a: str | RGBA,
        color_b: str | RGBA,
        threshold: int = 2,
    ) -> None:
        ca = parse_color(color_a)
        cb = parse_color(color_b)
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                val = BAYER_2X2[yy & 1][xx & 1]
                self.px(xx, yy, ca if val < threshold else cb)

    def line(self, x0: int, y0: int, x1: int, y1: int, color: str | RGBA, blend: bool = False) -> None:
        dx = abs(x1 - x0)
        dy = -abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx + dy
        while True:
            self.px(x0, y0, color, blend=blend)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 >= dy:
                err += dy
                x0 += sx
            if e2 <= dx:
                err += dx
                y0 += sy

    def ellipse(
        self,
        cx: float,
        cy: float,
        rx: float,
        ry: float,
        color: str | RGBA,
        fill: bool = True,
        blend: bool = False,
    ) -> None:
        if rx <= 0 or ry <= 0:
            return
        x0 = max(0, int(cx - rx - 1))
        x1 = min(self.width - 1, int(cx + rx + 1))
        y0 = max(0, int(cy - ry - 1))
        y1 = min(self.height - 1, int(cy + ry + 1))
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                nx = (x + 0.5 - cx) / rx
                ny = (y + 0.5 - cy) / ry
                d = nx * nx + ny * ny
                if fill:
                    if d <= 1.0:
                        self.px(x, y, color, blend=blend)
                else:
                    if 0.65 <= d <= 1.05:
                        self.px(x, y, color, blend=blend)

    def circle(self, cx: float, cy: float, r: float, color: str | RGBA, fill: bool = True, blend: bool = False) -> None:
        self.ellipse(cx, cy, r, r, color, fill=fill, blend=blend)

    def blit(self, src: PixelCanvas, ox: int = 0, oy: int = 0, blend: bool = True) -> None:
        for sy in range(src.height):
            for sx in range(src.width):
                px = src.grid[sy][sx]
                if px[3] == 0:
                    continue
                self.px(ox + sx, oy + sy, px, blend=blend)

    def stamp_grid(self, rows: Iterable[str], palette: Mapping[str, str | RGBA], ox: int = 0, oy: int = 0) -> None:
        """Stamp an ASCII pixel matrix where '.' and ' ' are transparent."""
        parsed = {k: parse_color(v) for k, v in palette.items()}
        for ry, row in enumerate(rows):
            for rx, ch in enumerate(row):
                if ch in (".", " "):
                    continue
                if ch not in parsed:
                    raise KeyError(f"Missing palette key {ch!r} at ({rx}, {ry})")
                self.px(ox + rx, oy + ry, parsed[ch], blend=True)

    def outline(self, color: str | RGBA, diagonal: bool = False) -> PixelCanvas:
        """Return a new canvas with a 1px crisp silhouette outline around opaque pixels."""
        out = self.clone()
        oc = parse_color(color)
        neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        if diagonal:
            neighbors.extend([(-1, -1), (1, -1), (-1, 1), (1, 1)])
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x][3] > 0:
                    continue
                for dx, dy in neighbors:
                    nx, ny = x + dx, y + dy
                    if self.in_bounds(nx, ny) and self.grid[ny][nx][3] > 0:
                        out.grid[y][x] = oc
                        break
        return out

    def to_image(self) -> Image.Image:
        img = Image.new("RGBA", (self.width, self.height))
        flat = [px for row in self.grid for px in row]
        img.putdata(flat)
        return img


def compose_sheet(frames: list[PixelCanvas]) -> PixelCanvas:
    """Pack equal-sized frames horizontally into a sprite sheet."""
    if not frames:
        raise ValueError("compose_sheet requires at least one frame")
    w = frames[0].width
    h = frames[0].height
    sheet = PixelCanvas(w * len(frames), h)
    for i, frame in enumerate(frames):
        if frame.width != w or frame.height != h:
            raise ValueError("All sprite sheet frames must share identical dimensions")
        sheet.blit(frame, ox=i * w, oy=0, blend=False)
    return sheet


def save_png(canvas: PixelCanvas, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    canvas.to_image().save(path, format="PNG", optimize=True)


def save_pixel_svg(canvas: PixelCanvas, path: Path) -> None:
    """Serialize pixel grid into RLE-merged horizontal `<rect>` elements with crispEdges."""
    path.parent.mkdir(parents=True, exist_ok=True)
    rects: list[str] = []
    for y in range(canvas.height):
        row = canvas.grid[y]
        x = 0
        while x < canvas.width:
            px = row[x]
            if px[3] == 0:
                x += 1
                continue
            run = 1
            while x + run < canvas.width and row[x + run] == px:
                run += 1
            fill = hex_of(px[:3] + (255,))
            if px[3] < 255:
                op = round(px[3] / 255.0, 3)
                rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{fill}" fill-opacity="{op}"/>')
            else:
                rects.append(f'<rect x="{x}" y="{y}" width="{run}" height="1" fill="{fill}"/>')
            x += run
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {canvas.width} {canvas.height}" '
        f'shape-rendering="crispEdges" aria-hidden="true">'
        + "".join(rects)
        + "</svg>\n"
    )
    path.write_text(svg, encoding="utf-8")
