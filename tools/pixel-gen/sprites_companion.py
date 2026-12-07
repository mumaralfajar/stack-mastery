"""5-state 32x32 animated Packet-Bot Drone sprite sheets (idle, hover, celebrate, correct, wrong)."""

from __future__ import annotations

from canvas_util import PixelCanvas, compose_sheet
from palettes import COMPANION_STATES


def _draw_drone(state: str, frame: int) -> PixelCanvas:
    """Packet-Bot Drone (32x32, 4 frames per state)."""
    c = PixelCanvas(32, 32)
    bob = (0, -1, 0, 1)[frame] if state != "celebrate" else (0, -2, -3, -1)[frame]
    tilt = 1 if (state == "wrong" and frame in (1, 3)) else 0
    ox = tilt
    oy = 5 + bob

    sw = 7 if bob >= 0 else 5
    c.ellipse(16, 28, sw, 1.5, "#070b14", fill=True)

    ant_c = "#ff7c72" if state == "wrong" else ("#3ee0a1" if state == "correct" else "#38bdf8")
    c.vline(15 + ox, oy - 3, 4, "#486796")
    c.vline(16 + ox, oy - 3, 4, "#486796")
    tip_c = "#ffffff" if (state in ("hover", "celebrate") and frame % 2 == 0) else ant_c
    c.rect(14 + ox, oy - 5, 4, 2, "#070b14")
    c.rect(15 + ox, oy - 5, 2, 2, tip_c)

    wing_dy = (-1, 0, 1, 0)[frame] if state == "hover" else 0
    c.rect(4 + ox, oy + 6 + wing_dy, 4, 7, "#070b14")
    c.rect(5 + ox, oy + 7 + wing_dy, 2, 5, "#3b47d6")
    c.rect(24 + ox, oy + 6 - wing_dy, 4, 7, "#070b14")
    c.rect(25 + ox, oy + 7 - wing_dy, 2, 5, "#3b47d6")

    c.rect(7 + ox, oy + 1, 18, 17, "#070b14")
    for pt in [(7 + ox, oy + 1), (24 + ox, oy + 1), (7 + ox, oy + 17), (24 + ox, oy + 17)]:
        c.px(*pt, (0, 0, 0, 0))
    c.rect(8 + ox, oy + 2, 16, 15, "#223454")
    c.hline(9 + ox, oy + 2, 14, "#5672a1")
    c.hline(9 + ox, oy + 16, 14, "#101a2d")

    c.rect(9 + ox, oy + 4, 14, 9, "#070b14")
    c.rect(10 + ox, oy + 5, 12, 7, "#0b1528")

    if state == "idle":
        if frame == 2:
            c.hline(11 + ox, oy + 8, 3, "#62d6ff")
            c.hline(18 + ox, oy + 8, 3, "#62d6ff")
        else:
            c.rect(11 + ox, oy + 7, 3, 3, "#62d6ff")
            c.px(11 + ox, oy + 7, "#ffffff")
            c.rect(18 + ox, oy + 7, 3, 3, "#62d6ff")
            c.px(18 + ox, oy + 7, "#ffffff")
    elif state == "hover":
        c.rect(11 + ox, oy + 6, 3, 4, "#62d6ff")
        c.px(12 + ox, oy + 7, "#ffffff")
        c.rect(18 + ox, oy + 6, 3, 4, "#62d6ff")
        c.px(19 + ox, oy + 7, "#ffffff")
        c.hline(14 + ox, oy + 10, 4, "#38bdf8")
    elif state == "celebrate":
        for ex in (11 + ox, 18 + ox):
            c.px(ex, oy + 9, "#62d6ff")
            c.px(ex + 1, oy + 8, "#ffffff")
            c.px(ex + 2, oy + 9, "#62d6ff")
        c.hline(14 + ox, oy + 10, 4, "#f7ce46")
        if frame % 2 == 0:
            c.px(3, oy + 2, "#62d6ff")
            c.px(28, oy + 3, "#f7ce46")
            c.px(5, oy + 15, "#b79cff")
        else:
            c.px(4, oy + 1, "#f7ce46")
            c.px(27, oy + 2, "#62d6ff")
            c.px(26, oy + 15, "#b79cff")
    elif state == "correct":
        c.px(12 + ox, oy + 9, "#3ee0a1")
        c.px(13 + ox, oy + 10, "#3ee0a1")
        c.px(14 + ox, oy + 10, "#ffffff")
        c.px(15 + ox, oy + 9, "#3ee0a1")
        c.px(16 + ox, oy + 8, "#3ee0a1")
        c.px(17 + ox, oy + 7, "#ffffff")
        c.px(18 + ox, oy + 6, "#3ee0a1")
        if frame in (0, 2):
            c.px(6, oy + 4, "#3ee0a1")
            c.px(26, oy + 4, "#3ee0a1")
    else:
        c.px(11 + ox, oy + 7, "#ff7c72")
        c.px(13 + ox, oy + 7, "#ff7c72")
        c.px(12 + ox, oy + 8, "#ffffff")
        c.px(11 + ox, oy + 9, "#ff7c72")
        c.px(13 + ox, oy + 9, "#ff7c72")
        c.px(18 + ox, oy + 7, "#ff7c72")
        c.px(20 + ox, oy + 7, "#ff7c72")
        c.px(19 + ox, oy + 8, "#ffffff")
        c.px(18 + ox, oy + 9, "#ff7c72")
        c.px(20 + ox, oy + 9, "#ff7c72")
        c.px(26, oy + 2 + (frame % 2), "#f5b955")

    c.rect(12 + ox, oy + 18, 8, 2, "#101a2d")
    flame_h = (2, 3, 2, 1)[frame] if state != "celebrate" else (3, 4, 3, 4)[frame]
    flame_c = "#ff7c72" if state == "wrong" else "#38bdf8"
    c.rect(14 + ox, oy + 20, 4, flame_h, flame_c)
    c.rect(15 + ox, oy + 20, 2, max(1, flame_h - 1), "#ffffff")
    return c


def build_companion_assets() -> dict[str, PixelCanvas]:
    """Generate 5 state sprite sheets (128x32) plus single 32x32 preview frame."""
    out: dict[str, PixelCanvas] = {}
    for state in COMPANION_STATES:
        frames = [_draw_drone(state, f) for f in range(4)]
        out[f"companion/{state}-sheet"] = compose_sheet(frames)
        if state == "idle":
            out["companion/preview"] = frames[0]
    return out
