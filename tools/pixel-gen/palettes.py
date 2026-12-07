"""Cyber-Blueprint Terminal RPG palette, 3-stop shading ramps, and metadata for Stack Mastery."""

from __future__ import annotations

from dataclasses import dataclass

TRACK_IDS = ("csharp", "aspnet", "go", "sql", "css", "react", "angular", "flutter", "cs", "sysdesign")
EXTRA_ICON_IDS = ("interview", "break")
ALL_ICON_IDS = TRACK_IDS + EXTRA_ICON_IDS
UI_ICON_IDS = ("search", "sun", "moon", "menu", "close", "controls", "chevron")
MEDAL_IDS = ("learn", "check", "teach", "mastered", "streak", "focus")
COMPANION_STATES = ("idle", "hover", "celebrate", "correct", "wrong")


@dataclass(frozen=True)
class Ramp:
    dark: str
    mid: str
    bright: str
    highlight: str


@dataclass(frozen=True)
class ThemeSurfacePalette:
    bg: str
    void: str
    surface: str
    sunken: str
    text: str
    muted: str
    border: str
    border_hi: str
    border_lo: str
    accent: str
    good: str
    bad: str
    code_bg: str


@dataclass(frozen=True)
class PixelPackSpec:
    id: str
    name: str
    subtitle: str
    font_display: str
    companion_name: str
    companion_desc: str
    dark: ThemeSurfacePalette
    light: ThemeSurfacePalette
    outline: str
    frame_dark: str
    frame_mid: str
    frame_light: str
    frame_accent: str
    ramps: dict[str, Ramp]


def _make_ramps(base: dict[str, tuple[str, str, str, str]]) -> dict[str, Ramp]:
    return {k: Ramp(d, m, b, h) for k, (d, m, b, h) in base.items()}


PIXEL_SPEC = PixelPackSpec(
    id="cyber-blueprint",
    name="Cyber-Blueprint Terminal RPG",
    subtitle="Obsidian & blueprint grids, neon track circuits, chamfered terminal plates",
    font_display='"Silkscreen", ui-monospace, monospace',
    companion_name="Packet-Bot Drone",
    companion_desc="Hovering diagnostic drone with cyan HUD visor and thruster sparks",
    dark=ThemeSurfacePalette(
        bg="#090d16",
        void="#050810",
        surface="#111827",
        sunken="#182235",
        text="#eaf2ff",
        muted="#9fb0c9",
        border="#2a3a57",
        border_hi="#5672a1",
        border_lo="#060910",
        accent="#62d6ff",
        good="#3ee0a1",
        bad="#ff7c72",
        code_bg="#060910",
    ),
    light=ThemeSurfacePalette(
        bg="#f1f5fb",
        void="#e6edf7",
        surface="#ffffff",
        sunken="#e6edf7",
        text="#101a2e",
        muted="#41506b",
        border="#8aa2c2",
        border_hi="#ffffff",
        border_lo="#536b8c",
        accent="#2938c7",
        good="#0c7249",
        bad="#ba2c24",
        code_bg="#0c1220",
    ),
    outline="#070b14",
    frame_dark="#101a2d",
    frame_mid="#223454",
    frame_light="#486796",
    frame_accent="#38bdf8",
    ramps=_make_ramps(
        {
            "csharp": ("#3b1c78", "#7c3aed", "#b79cff", "#ede4ff"),
            "aspnet": ("#272273", "#4f46e5", "#818cf8", "#dce1ff"),
            "go": ("#0a4c5c", "#0891b2", "#22d3ee", "#cdf9ff"),
            "sql": ("#6b3508", "#d97706", "#f5b955", "#fff0c2"),
            "css": ("#094d46", "#0d9488", "#2dd4bf", "#ccfbf1"),
            "react": ("#09476b", "#0284c7", "#38bdf8", "#d8f3ff"),
            "angular": ("#69123a", "#be185d", "#f472b6", "#ffdcf0"),
            "flutter": ("#153075", "#2563eb", "#60a5fa", "#dbeafe"),
            "cs": ("#6d122b", "#e11d48", "#fb7185", "#ffe0e6"),
            "sysdesign": ("#6c2709", "#ea580c", "#fb923c", "#ffebd6"),
            "interview": ("#2b3375", "#4f5be0", "#8b95ff", "#e0e4ff"),
            "break": ("#0b5046", "#10b981", "#4fd19a", "#d8fff0"),
            "gold": ("#754b08", "#d99b18", "#f7ce46", "#fff6bd"),
            "good": ("#0b4d32", "#0f8c59", "#4fd19a", "#d5ffec"),
            "bad": ("#6e1d18", "#cc382e", "#ff8b7e", "#ffe2de"),
            "accent": ("#1c3278", "#3b47d6", "#62d6ff", "#e3f8ff"),
        }
    ),
)
