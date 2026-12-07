"""Cyber-Blueprint pixel-grid brand logo, 12 track/workspace emblems, 7 UI icons, and 6 mastery medals."""

from __future__ import annotations

from canvas_util import PixelCanvas
from palettes import ALL_ICON_IDS, MEDAL_IDS, UI_ICON_IDS, PixelPackSpec


def _glyph_palette(spec: PixelPackSpec, ramp_key: str) -> dict[str, str]:
    r = spec.ramps[ramp_key]
    return {
        "O": spec.outline,
        "D": r.dark,
        "M": r.mid,
        "B": r.bright,
        "H": r.highlight,
        "W": "#ffffff",
        "G": spec.ramps["gold"].bright,
        "g": spec.ramps["gold"].mid,
        "d": spec.ramps["gold"].dark,
        "C": spec.frame_dark,
        "F": spec.frame_mid,
        "L": spec.frame_light,
        "A": spec.frame_accent,
    }


def make_brand_logo(spec: PixelPackSpec) -> PixelCanvas:
    """32x32 chamfered cyber-blueprint microchip Stack Mastery '>M' mark."""
    c = PixelCanvas(32, 32)
    c.rect(2, 2, 28, 28, "#070b14")
    c.rect(3, 3, 26, 26, "#0f172a")
    c.rect(4, 4, 24, 24, "#0b1222")
    for px_x, px_y in [(2, 2), (29, 2), (2, 29), (29, 29)]:
        c.px(px_x, px_y, (0, 0, 0, 0))
    for k in (10, 16, 22):
        c.hline(5, k, 22, "#17233b")
        c.vline(k, 5, 22, "#17233b")
    c.rect(3, 3, 26, 26, "#284169", fill=False)
    c.hline(3, 3, 5, "#38bdf8")
    c.vline(3, 3, 5, "#38bdf8")
    c.hline(24, 3, 5, "#38bdf8")
    c.vline(28, 3, 5, "#38bdf8")
    c.hline(3, 28, 5, "#38bdf8")
    c.vline(3, 24, 5, "#38bdf8")
    c.hline(24, 28, 5, "#38bdf8")
    c.vline(28, 24, 5, "#38bdf8")
    for p in (9, 15, 21):
        c.rect(p, 0, 2, 2, "#38bdf8")
        c.rect(p, 30, 2, 2, "#38bdf8")
        c.rect(0, p, 2, 2, "#62d6ff")
        c.rect(30, p, 2, 2, "#62d6ff")

    gt_rows = [
        "XX.....",
        ".XX....",
        "..XX...",
        "...XX..",
        "....XX.",
        ".....XX",
        ".....XX",
        "....XX.",
        "...XX..",
        "..XX...",
        ".XX....",
        "XX.....",
    ]
    c.stamp_grid(gt_rows, {"X": "#38bdf8"}, ox=6, oy=10)
    c.px(6, 10, "#cdf9ff")
    c.px(7, 10, "#cdf9ff")
    c.px(8, 11, "#cdf9ff")

    m_rows = [
        "XX.......XX",
        "XXX.....XXX",
        "XXXX...XXXX",
        "XX.XX.XX.XX",
        "XX..XXX..XX",
        "XX...X...XX",
        "XX.......XX",
        "XX.......XX",
        "XX.......XX",
        "XX.......XX",
        "XX.......XX",
        "SS.......SS",
    ]
    c.stamp_grid(m_rows, {"X": "#f2f6ff", "S": "#9fb0c9"}, ox=14, oy=10)
    c.rect(25, 20, 2, 2, "#38bdf8")
    c.px(25, 20, "#cdf9ff")
    return c


CORE_MATRICES: dict[str, list[str]] = {
    "csharp": [
        "......OOOO......",
        "....OOBBBBOO....",
        "..OOBBMMMMBBOO..",
        ".OBBMMHHHHMMBBO.",
        ".OBMHHOOOOHHMBO.",
        ".OBMHO....OHMBO.",
        ".OBMHO.MM.OHMBO.",
        ".OBMHO.BB.OHMBO.",
        ".OBMHO.MM.OHMBO.",
        ".OBMHO....OHMBO.",
        ".OBMHHOOOOHHMBO.",
        ".OBBMDDDDDDMMBO.",
        "..OOBDDDDDDBOO..",
        "....OODDDDOO....",
        "......OOOO......",
        "................",
    ],
    "aspnet": [
        ".....OOOOOO.....",
        "...OOBBHHBBOO...",
        "..OBBMMBBMMBBO..",
        ".OBMMOBBBBMOMBO.",
        ".OBMO.MBBM.OMBO.",
        "OBMOOOOOOOOOOMBO",
        "OBMBBMMMMMMBBMBO",
        "OBMOOOBBBBOOOMBO",
        "OBMOOOBBBBOOOMBO",
        "OBMDDMMMMMMDDMBO",
        "OBDOOOOOOOOOODBO",
        ".OBDO.DDDD.ODBO.",
        ".OBDDODDDDODDBO.",
        "..OODDDDDDDDOO..",
        "...OODDDDDDOO...",
        ".....OOOOOO.....",
    ],
    "go": [
        "................",
        "......OOOOOO....",
        "....OOBBHHBBOO..",
        "..OOBBMMMMMMBBO.",
        ".OOOOOBMHHMBBMBO",
        "..OOOBMHOOHMBMBO",
        "....OBMHOOHMBMBO",
        ".OOOOBMHBBHMBMBO",
        "....OBMDDDDMBMBO",
        "..OOOBDDDDDDMBBO",
        ".OOOOOODDDDDDBOO",
        "....OODDDDDDOO..",
        "......OOOOOO....",
        "................",
        "................",
        "................",
    ],
    "sql": [
        "....OOOOOOOO....",
        "..OOBBHHHHBBOO..",
        ".OBBMMMMMMMMBBO.",
        ".OBDDDDDDDDDDBO.",
        ".OBMMOOOOOOMMBO.",
        ".OBMMBBBBBBMMBO.",
        ".OBDDDDDDDDDDBO.",
        ".OBMMOOOOOOMMBO.",
        ".OBMMBBBBBBMMBO.",
        ".OBDDDDDDDDDDBO.",
        ".OBMMOOOOOOMMBO.",
        ".OBDDBBBBBBDDBO.",
        "..OODDDDDDDDOO..",
        "....OOOOOOOO....",
        "................",
        "................",
    ],
    "css": [
        "....OOOOOOOO....",
        "..OOBBHHHHBBOO..",
        ".OBBMMMMMMMMBBO.",
        ".OBMOOOOOOOOOBO.",
        ".OBMOBBBBBBMOBO.",
        ".OBMOMMMMMMMOBO.",
        ".OBMO..OOBBMOBO.",
        ".OBMOBBMMMMMOBO.",
        ".OBMOBBBBBBMOBO.",
        ".OBMOOOOOOBMOBO.",
        "..OBDDDDDDDMBO..",
        "..OOBDDDDDDBOO..",
        "...OOBDDDDBOO...",
        "....OODDDDOO....",
        "......OOOO......",
        "................",
    ],
    "react": [
        "......OOOO......",
        ".....OBMMBO.....",
        "..OO.OBMMBO.OO..",
        ".OBBOO.OO.OOBBO.",
        ".OBMBOOOOOOBMBO.",
        "..OOBBHHHHBBOO..",
        "...OOBWWWWBOO...",
        "..OOBBHHHHBBOO..",
        ".OBMBOOOOOOBMBO.",
        ".OBBOO.OO.OOBBO.",
        "..OO.OBMMBO.OO..",
        ".....OBMMBO.....",
        "......OOOO......",
        "................",
        "................",
        "................",
    ],
    "angular": [
        ".......OO.......",
        ".....OOBBOO.....",
        "...OOBBHHBBOO...",
        ".OOBBMMWWMMBBOO.",
        ".OBBMMWWWWMMBBO.",
        ".OBMMWWOOWWMMBO.",
        ".OBMMWOOOOOWMBO.",
        ".OBMMWWWWWWWMBO.",
        ".OBMMWOOOOOWMBO.",
        ".OBMMWO..OWMMBO.",
        "..OBDDO..ODDBO..",
        "..OOBDO..ODBOO..",
        "...OODDDDDDOO...",
        "....OODDDDOO....",
        "......OOOO......",
        "................",
    ],
    "flutter": [
        ".......OOOOOO...",
        "......OBBHHBBO..",
        ".....OBBMMMMBO..",
        "....OBBMMMMBO...",
        "...OBBMMMMBO....",
        "..OBBMMMMBO.....",
        ".OBBMMMMBO......",
        "..OOBBMBOO.OOOO.",
        "....OOBBOOBBHHBO",
        ".....OBBBMMMMBO.",
        "....OBBMMMMBBO..",
        ".....OOBDDDOO...",
        "......OODDDDOO..",
        ".......OODDDDBO.",
        "........OOOOOO..",
        "................",
    ],
    "cs": [
        ".....OOOOOO.....",
        ".....OBHHBO.....",
        ".....OBMMBO.....",
        ".....OOOOOO.....",
        "....OO.OO.OO....",
        "..OOO......OOO..",
        ".OBBBO....OBBBO.",
        ".OBMBO....OBMBO.",
        ".OOOOO....OOOOO.",
        "..OO.OO..OO.OO..",
        ".OO...OOOO...OO.",
        "OBBO..OBBO..OBBO",
        "ODDO..ODDO..ODDO",
        "OOOO..OOOO..OOOO",
        "................",
        "................",
    ],
    "sysdesign": [
        ".....OOOOOO.....",
        ".....OBHHBO.....",
        ".....ODMMDO.....",
        ".....OOOOOO.....",
        ".......OO.......",
        "..OOOOOOOOOOOO..",
        "..OO........OO..",
        ".OOOO......OOOO.",
        ".OBBO......OBBO.",
        ".ODDO......ODDO.",
        ".OOOO......OOOO.",
        "..OO........OO..",
        "...O..OOOO..O...",
        "....OOBBBBOO....",
        "....OODDDDOO....",
        "......OOOO......",
    ],
    "interview": [
        "....OOOOOOOO....",
        "....OBHHHHBO....",
        ".OOOOOOOOOOOOOO.",
        "OBBMMMMMMMMMMBBO",
        "OBMHHHHHHHHHHMBO",
        "OBDDDDGGGGDDDDBO",
        "OBDDDDGGGGDDDDBO",
        "OBMOOOOOOOOOOMBO",
        "OBMMDDDDDDDDMMBO",
        "OBMMDDDDDDDDMMBO",
        "OBDDDDDDDDDDDDBO",
        "OBDDDDDDDDDDDDBO",
        ".OOOOOOOOOOOOOO.",
        "................",
        "................",
        "................",
    ],
    "break": [
        ".....OOOOOO.....",
        "....OBBHHBBO....",
        ".OOOOOBMMBOOOOO.",
        "OBBHHBOMMOBBHHBO",
        "OBMMMBGGGGMBMMBO",
        ".OOOOGWWWWGOOOO.",
        "...OOGGGGGGOO...",
        ".OOBBOGGGOBBBO..",
        "OBBMMBOOOOBMMBBO",
        "OBDDDDO..ODDDDBO",
        ".OOOOO....OOOOO.",
        "......OOOO......",
        ".....ODDDDO.....",
        "......OOOO......",
        "................",
        "................",
    ],
}


def make_track_icon(spec: PixelPackSpec, icon_id: str) -> PixelCanvas:
    """24x24 LCD microchip emblem for each of the 10 tracks + interview + break."""
    c = PixelCanvas(24, 24)
    ramp = spec.ramps[icon_id]
    pal = _glyph_palette(spec, icon_id)

    c.rect(1, 1, 22, 22, spec.outline)
    c.rect(2, 2, 20, 20, "#0b1220")
    c.rect(2, 2, 20, 20, spec.frame_mid, fill=False)
    for (px_x, px_y) in [(2, 2), (19, 2), (2, 19), (19, 19)]:
        c.rect(px_x, px_y, 3, 3, ramp.mid)
    c.px(2, 2, ramp.bright)
    c.px(21, 2, ramp.bright)
    c.px(2, 21, ramp.bright)
    c.px(21, 21, ramp.bright)
    for p in (7, 11, 15):
        c.rect(p, 0, 2, 1, spec.frame_light)
        c.rect(p, 23, 2, 1, spec.frame_light)

    c.stamp_grid(CORE_MATRICES[icon_id], pal, ox=4, oy=4)
    if icon_id == "csharp":
        c.hline(11, 10, 4, "#ffffff")
        c.hline(11, 12, 4, "#ffffff")
        c.vline(12, 9, 5, "#ffffff")
        c.vline(14, 9, 5, "#ffffff")
    return c


UI_MATRICES: dict[str, list[str]] = {
    "search": [
        "....OOOOOO......",
        "..OOBBHHBBOO....",
        ".OBBM....MBBO...",
        ".OBM..HH..MBO...",
        "OBM........MBO..",
        "OBM........MBO..",
        "OBM........MBO..",
        ".OBM......MBO...",
        ".OBBM....MBBO...",
        "..OOBBMMBBOO....",
        "....OOOOOOBO....",
        ".........OBBBO..",
        "..........OBBBO.",
        "...........OBBBO",
        "............OOOO",
        "................",
    ],
    "sun": [
        ".......OO.......",
        "..OO...BB...OO..",
        "..OBO..BB..OBO..",
        "....OOBBBBOO....",
        "...OBBHHHHBBO...",
        "..OBBMMMMMMBBO..",
        "OOBBMHHHHHHMBBOO",
        "BBBMMHHHHHHMMBBB",
        "OOBBMMMMMMMMBBOO",
        "..OBBMMMMMMBBO..",
        "...OBBDDDDDDO...",
        "....OODDDDOO....",
        "..OBO..DD..OBO..",
        "..OO...DD...OO..",
        ".......OO.......",
        "................",
    ],
    "moon": [
        ".....OOOOOO.....",
        "...OOBBHHBBOO...",
        "..OBBHHMMBBO....",
        ".OBBHHMMBO......",
        ".OBBMMBO........",
        "OBBMMBO.........",
        "OBBMMBO.........",
        "OBBMMBO.........",
        "OBBMMBO.....OO..",
        ".OBBMMBO...OBBO.",
        ".OBBMMBBO...OO..",
        "..OBBMMBBBOO....",
        "...OOBBMMBBOO...",
        ".....OOOOOOO....",
        "................",
        "................",
    ],
    "menu": [
        "................",
        ".OOOOOOOOOOOOOO.",
        ".OBBHHHHHHHHBBO.",
        ".ODDDDDDDDDDDDO.",
        ".OOOOOOOOOOOOOO.",
        "................",
        ".OOOOOOOOOOOOOO.",
        ".OBBMMMMMMMMBBO.",
        ".ODDDDDDDDDDDDO.",
        ".OOOOOOOOOOOOOO.",
        "................",
        ".OOOOOOOOOOOOOO.",
        ".OBBMMMMMMMMBBO.",
        ".ODDDDDDDDDDDDO.",
        ".OOOOOOOOOOOOOO.",
        "................",
    ],
    "close": [
        "................",
        ".OOO........OOO.",
        ".OBBO......OBBO.",
        "..OBBO....OBBO..",
        "...OBBO..OBBO...",
        "....OBBOOBBO....",
        ".....OBHHBO.....",
        ".....OBMMBO.....",
        "....OBBOOBBO....",
        "...OBBO..OBBO...",
        "..OBBO....OBBO..",
        ".OBBO......OBBO.",
        ".ODDO......ODDO.",
        ".OOO........OOO.",
        "................",
        "................",
    ],
    "controls": [
        "..OO........OO..",
        ".OBBO......OBBO.",
        "..OO........OO..",
        ".OOOOOOOOOOOOOO.",
        "OBBHHHHHHHHHHBBO",
        "OBMMOOMMMMOOMMBO",
        "OBMMOOBBBBOOMMBO",
        "OBMMOOMMMMOOMMBO",
        "OBMMDDDDDDDDMMBO",
        "OBDDDDDDDDDDDDBO",
        ".OOOOOOOOOOOOOO.",
        "....OO....OO....",
        "...OBBO..OBBO...",
        "....OO....OO....",
        "................",
        "................",
    ],
    "chevron": [
        "................",
        "................",
        "....OOO.........",
        "....OBBO........",
        ".....OBBO.......",
        "......OBBO......",
        ".......OBBO.....",
        "........OBBO....",
        "........ODDO....",
        ".......ODDO.....",
        "......ODDO......",
        ".....ODDO.......",
        "....ODDO........",
        "....OOO.........",
        "................",
        "................",
    ],
}


def make_ui_icon(spec: PixelPackSpec, ui_id: str) -> PixelCanvas:
    """16x16 Cyber-Blueprint utility icon."""
    c = PixelCanvas(16, 16)
    ramp_key = "gold" if ui_id in ("sun", "moon") else "accent"
    c.stamp_grid(UI_MATRICES[ui_id], _glyph_palette(spec, ramp_key))
    return c


MEDAL_MATRICES: dict[str, list[str]] = {
    "learn": [
        "....OOOOOOOOOOOO....",
        "...OBBHHHHHHHHBBO...",
        "..OBBMMMMMMMMMMBBO..",
        "..OBMOOBBBBBBOOMBO..",
        "..OBMOBHHHHHHBOMBO..",
        "..OBMOBMMWWMMBOMBO..",
        "..OBMOBMMMMMMBOMBO..",
        "..OBMOOBBBBBBOOMBO..",
        "..OBDDDDDDDDDDDDBO..",
        "...OODDDDDDDDDDOO...",
        ".....OO..OO..OO.....",
        "....OBB..BB..BBO....",
        "....OOO..OO..OOO....",
        "....................",
    ],
    "check": [
        ".....OOOOOOOOOO.....",
        "...OOBBHHHHHHBBOO...",
        "..OBBMMMMMMMMMMBBO..",
        ".OBBMMBBBBBBBBMMBBO.",
        ".OBMMBMMMMMMWWBMMBO.",
        ".OBMMBMMMMMWWWBMMBO.",
        ".OBMMBMMWWMWWMBMMBO.",
        ".OBMMBMWWWWWWMBMMBO.",
        ".OBMMBMMWWWWMMBMMBO.",
        ".OBMMBMMMWWMMMBMMBO.",
        ".OBDDBBBBBBBBBBDDBO.",
        "..OODDDDDDDDDDDDOO..",
        "...OODDDDDDDDDDOO...",
        ".....OOOOOOOOOO.....",
    ],
    "teach": [
        "........OOOO........",
        "......OOBHHBOO......",
        ".....OBBMWWMBBO.....",
        "....OBMMWWWWMMBO....",
        "....OBMMWWWWMMBO....",
        ".....OBMMWWMMBO.....",
        "......OBBBBBBO......",
        "......OOGGGGOO......",
        "..OO...OOGGOO...OO..",
        ".OBBO..OOGGOO..OBBO.",
        "..OO....OOOO....OO..",
        "....................",
        "....................",
        "....................",
    ],
    "mastered": [
        "..OO....OOOO....OO..",
        ".OBBO..OBHHBO..OBBO.",
        ".OBBBOOBBWWBBOOBBBO.",
        ".OBMMBBMMWWMMBBMMBO.",
        ".OBMMGGMMGGMMGGMMBO.",
        ".OBBMMMMMMMMMMMMBBO.",
        "..OBBHHHHHHHHHHBBO..",
        "..OBGGGGGGGGGGGGBO..",
        "..OOBDDDDDDDDDDBOO..",
        "...OOOOOOOOOOOOOO...",
        "....................",
        "....................",
        "....................",
        "....................",
    ],
    "streak": [
        "........OO..........",
        ".......OBBO.........",
        "......OBHHBO........",
        ".....OBBWWBBO...OO..",
        "....OBBWWWWBBO.OBBO.",
        "...OBBMWWWWMMBOBBBO.",
        "..OBBMMWWWWWWMMMBBO.",
        "..OBMMWWWWWWWWWWMMO.",
        "..OBMMGGGGGGGGGGMMO.",
        "..OBDDGGGGGGGGGGDBO.",
        "...OODDDDDDDDDDDOO..",
        "....OODDDDDDDDOO....",
        "......OOOOOOOO......",
        "....................",
    ],
    "focus": [
        "......OOOOOOOO......",
        "......OGGHHGGO......",
        "...OOOOOOOOOOOOOO...",
        "..OBBHHHHHHHHHHBBO..",
        ".OBBMMMMMMMMMMMMBBO.",
        ".OBMHHMMMMWMMMHHMBO.",
        ".OBMMHMMMMWMMMHMMBO.",
        ".OBMMMMMMMWWMMMMMBO.",
        ".OBMMMMMMMWWWMMMMBO.",
        ".OBMMMMMMMMMMMMMMBO.",
        ".OBDDDDDDDDDDDDDDBO.",
        "..OODDDDDDDDDDDDOO..",
        "...OOBBBBBBBBBBOO...",
        ".....OOOOOOOOOO.....",
    ],
}


def make_medal(spec: PixelPackSpec, medal_id: str) -> PixelCanvas:
    """24x24 Cyber-Blueprint mastery & progression medal."""
    c = PixelCanvas(24, 24)
    ramp_map = {
        "learn": "react",
        "check": "good",
        "teach": "csharp",
        "mastered": "gold",
        "streak": "sysdesign",
        "focus": "gold",
    }
    pal = _glyph_palette(spec, ramp_map[medal_id])
    c.rect(2, 2, 20, 20, "#0b1220")
    c.rect(2, 2, 20, 20, spec.frame_mid, fill=False)
    c.px(2, 2, spec.ramps[ramp_map[medal_id]].bright)
    c.px(21, 2, spec.ramps[ramp_map[medal_id]].bright)
    c.px(2, 21, spec.ramps[ramp_map[medal_id]].bright)
    c.px(21, 21, spec.ramps[ramp_map[medal_id]].bright)
    c.stamp_grid(MEDAL_MATRICES[medal_id], pal, ox=2, oy=5)
    return c


def build_all_icons(spec: PixelPackSpec) -> dict[str, PixelCanvas]:
    """Generate brand logo, 12 track/workspace icons, 7 UI icons, and 6 medals."""
    out: dict[str, PixelCanvas] = {"brand/logo": make_brand_logo(spec)}
    for icon_id in ALL_ICON_IDS:
        out[f"icons/{icon_id}"] = make_track_icon(spec, icon_id)
    for ui_id in UI_ICON_IDS:
        out[f"ui-icons/{ui_id}"] = make_ui_icon(spec, ui_id)
    for medal_id in MEDAL_IDS:
        out[f"medals/{medal_id}"] = make_medal(spec, medal_id)
    return out
