"""Cyber-Blueprint 9-slice UI chrome, seamless background tiles, 240x48 banners, and 4-frame ambient props."""

from __future__ import annotations

from canvas_util import PixelCanvas, compose_sheet
from palettes import PixelPackSpec, ThemeSurfacePalette


def _panel_9slice(p: ThemeSurfacePalette, is_dark: bool, sunken: bool = False) -> PixelCanvas:
    """24x24 chamfered tech-bevel 9-slice panel tile (safe cut = 8px on all sides)."""
    c = PixelCanvas(24, 24)
    fill = p.sunken if sunken else p.surface

    c.rect(0, 0, 24, 24, p.border_lo)
    c.rect(1, 1, 22, 22, p.border)
    c.hline(1, 1, 22, p.border_hi)
    c.vline(1, 1, 22, p.border_hi)
    c.rect(2, 2, 20, 20, p.void if is_dark else p.sunken)
    c.rect(3, 3, 18, 18, fill)
    for pt in [(0, 0), (23, 0), (0, 23), (23, 23)]:
        c.px(*pt, (0, 0, 0, 0))
    tick = p.accent if not sunken else p.border_hi
    for cx, cy in [(1, 1), (20, 1), (1, 20), (20, 20)]:
        c.rect(cx, cy, 3, 3, tick)
    c.rect(2, 2, 2, 2, fill)
    c.rect(20, 2, 2, 2, fill)
    c.rect(2, 20, 2, 2, fill)
    c.rect(20, 20, 2, 2, fill)
    return c


def _button_9slice(spec: PixelPackSpec, p: ThemeSurfacePalette, hover: bool = False) -> PixelCanvas:
    """24x24 chamfered 9-slice RPG button (cut = 6px)."""
    c = PixelCanvas(24, 24)
    r = spec.ramps["accent"]
    base = r.bright if hover else r.mid
    top = r.highlight if hover else r.bright
    bot = r.mid if hover else r.dark

    c.rect(0, 0, 24, 24, spec.outline)
    for pt in [(0, 0), (23, 0), (0, 23), (23, 23)]:
        c.px(*pt, (0, 0, 0, 0))
    c.rect(1, 1, 22, 22, base)
    c.hline(2, 1, 20, top)
    c.hline(2, 2, 20, top)
    c.vline(1, 2, 19, top)
    c.hline(2, 21, 20, bot)
    c.hline(2, 22, 20, bot)
    c.vline(22, 2, 20, bot)
    c.px(2, 2, "#ffffff")
    c.px(21, 21, p.accent)
    return c


def _bar_frame(spec: PixelPackSpec, p: ThemeSurfacePalette) -> PixelCanvas:
    """24x12 9-slice XP progress bar frame (cut = 4px)."""
    c = PixelCanvas(24, 12)
    c.rect(0, 0, 24, 12, spec.outline)
    for pt in [(0, 0), (23, 0), (0, 11), (23, 11)]:
        c.px(*pt, (0, 0, 0, 0))
    c.rect(1, 1, 22, 10, p.border)
    c.hline(2, 1, 20, p.border_hi)
    c.rect(2, 2, 20, 8, p.sunken)
    c.hline(2, 2, 20, p.border_lo)
    return c


def _divider_strip(p: ThemeSurfacePalette) -> PixelCanvas:
    """64x8 horizontally seamless circuit trace divider."""
    c = PixelCanvas(64, 8)
    c.hline(0, 3, 64, p.border)
    c.hline(0, 4, 64, p.border_lo)
    for x in (0, 16, 32, 48):
        c.rect(x + 6, 2, 4, 4, p.border_hi)
        c.rect(x + 7, 3, 2, 2, p.accent)
    return c


def _pattern_tile(p: ThemeSurfacePalette, is_dark: bool) -> PixelCanvas:
    """32x32 subtle seamless drafting-blueprint micro-grid tile."""
    c = PixelCanvas(32, 32, p.bg)
    dot = p.sunken if is_dark else "#dce5f2"
    tick = p.border if is_dark else "#b4c5de"

    for i in range(0, 32, 16):
        for x in range(0, 32, 2):
            c.px(x, i, dot)
            c.px(i, x, dot)
    c.px(16, 16, tick)
    c.px(15, 16, dot)
    c.px(17, 16, dot)
    c.px(16, 15, dot)
    c.px(16, 17, dot)
    return c


def _hero_banner(spec: PixelPackSpec, is_dark: bool) -> PixelCanvas:
    """240x48 panoramic Cyber-Blueprint server skyline & packet reactor scene."""
    c = PixelCanvas(240, 48)
    sky_top = "#070b14" if is_dark else "#dbe6f5"
    sky_bot = "#0e172a" if is_dark else "#eef4fc"
    c.dither_rect(0, 0, 240, 24, sky_top, sky_bot, threshold=1)
    c.dither_rect(0, 24, 240, 24, sky_top, sky_bot, threshold=3)
    grid_c = "#172540" if is_dark else "#c6d6ed"
    for gx in range(0, 240, 16):
        c.vline(gx, 0, 48, grid_c)
    for gy in range(0, 48, 12):
        c.hline(0, gy, 240, grid_c)

    towers = [
        (10, 14, 18, 34, "react"),
        (32, 20, 14, 28, "go"),
        (52, 10, 20, 38, "csharp"),
        (168, 12, 18, 36, "sysdesign"),
        (192, 18, 16, 30, "sql"),
        (214, 14, 16, 34, "css"),
    ]
    body_c = "#121c33" if is_dark else "#33476b"
    rim_c = "#23365e" if is_dark else "#556f9c"
    for tx, ty, tw, th, ramp_k in towers:
        r = spec.ramps[ramp_k]
        c.rect(tx, ty, tw, th, body_c)
        c.hline(tx, ty, tw, rim_c)
        c.vline(tx, ty, th, rim_c)
        for ly in range(ty + 4, 44, 5):
            c.hline(tx + 3, ly, tw - 6, r.mid)
            c.px(tx + 3, ly, r.highlight)
        c.vline(tx + tw // 2, ty - 4, 4, rim_c)
        c.px(tx + tw // 2, ty - 5, r.bright)

    c.hline(0, 38, 240, "#1f3052" if is_dark else "#7b93ba")
    c.hline(0, 39, 240, "#38bdf8" if is_dark else "#2938c7")
    for px_x in range(82, 158, 8):
        c.rect(px_x, 38, 3, 2, "#62d6ff" if is_dark else "#ffffff")
    for d in range(10):
        c.hline(120 - d, 14 + d, d * 2 + 1, "#1e2e52")
        c.hline(120 - d, 32 - d, d * 2 + 1, "#1e2e52")
    for d in range(6):
        c.hline(120 - d, 18 + d, d * 2 + 1, "#38bdf8")
        c.hline(120 - d, 28 - d, d * 2 + 1, "#38bdf8")
    c.rect(118, 21, 5, 5, "#ffffff")
    return c


def _build_props() -> dict[str, PixelCanvas]:
    """Two 4-frame 16x16 Cyber-Blueprint ambient animated props (64x16 horizontal sheets)."""
    frames_a: list[PixelCanvas] = []
    frames_b: list[PixelCanvas] = []

    for f in range(4):
        ca = PixelCanvas(16, 16)
        ca.rect(6, 6, 4, 9, "#1f2e4d")
        ca.rect(5, 14, 6, 2, "#38bdf8")
        ca.rect(7, 3, 2, 3, "#62d6ff" if f in (0, 1) else "#2a3a57")
        if f == 0:
            ca.px(4, 3, "#62d6ff")
            ca.px(11, 3, "#62d6ff")
            ca.px(7, 1, "#ffffff")
        elif f == 1:
            ca.px(3, 2, "#38bdf8")
            ca.px(12, 2, "#38bdf8")
        frames_a.append(ca)

        cb = PixelCanvas(16, 16)
        dy = (0, -1, 0, 1)[f]
        crystal_c = "#b79cff" if f % 2 == 0 else "#62d6ff"
        cb.rect(6, 5 + dy, 4, 6, "#070b14")
        cb.rect(7, 4 + dy, 2, 8, crystal_c)
        cb.rect(6, 6 + dy, 4, 4, "#7c3aed")
        cb.px(7, 6 + dy, "#ffffff")
        cb.hline(5, 14, 6, "#2a3a57")
        frames_b.append(cb)

    return {
        "props/prop-a-sheet": compose_sheet(frames_a),
        "props/prop-b-sheet": compose_sheet(frames_b),
    }


def build_all_chrome(spec: PixelPackSpec) -> dict[str, PixelCanvas]:
    """Generate dark & light chrome, patterns, banners, and animated props."""
    out: dict[str, PixelCanvas] = {}
    for mode, p, is_dark in [("dark", spec.dark, True), ("light", spec.light, False)]:
        out[f"chrome/panel-{mode}"] = _panel_9slice(p, is_dark, sunken=False)
        out[f"chrome/sunken-{mode}"] = _panel_9slice(p, is_dark, sunken=True)
        out[f"chrome/btn-{mode}"] = _button_9slice(spec, p, hover=False)
        out[f"chrome/btn-hover-{mode}"] = _button_9slice(spec, p, hover=True)
        out[f"chrome/bar-frame-{mode}"] = _bar_frame(spec, p)
        out[f"chrome/divider-{mode}"] = _divider_strip(p)
        out[f"patterns/bg-{mode}"] = _pattern_tile(p, is_dark)
        out[f"banners/hero-{mode}"] = _hero_banner(spec, is_dark)
    out.update(_build_props())
    return out
