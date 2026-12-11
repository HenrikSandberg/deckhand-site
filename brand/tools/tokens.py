"""Deckhand design tokens: the single source. build.py turns this into JSON, CSS, Swift and Kotlin."""

MARK = {
    "pages": "M45 18C35 11 21 13 8 23c10 6 15 16 13 28-2 13 5 26 23 37-5-21-5-45 1-70Z M55 18c10-7 24-5 37 5-10 6-15 16-13 28 2 13-5 26-23 37 5-21 5-45-1-70Z",
    "needle": "m50 5 9 27-6 9-3-7-3 7-6-9 9-27Z m0 37 5 10-5 42-5-42 5-10Z",
}

# Mark finishes (pages, needle) — identical to Tools/build_icon_artwork.py in the Apple repo.
FINISHES = {
    "aether": ("#45D7D0", "#A6F7ED"),
    "common": ("#ACB7C8", "#E6ECF4"),
    "rare": ("#D5AA48", "#F7DA8F"),
    "mythic": ("#EE783B", "#FFC48A"),
}

PALETTE = {
    "midnight": {
        "50": "#EEF0FA", "100": "#DCE0F4", "200": "#B7BEE6", "300": "#8E98CF",
        "400": "#6874B3", "500": "#4B5596", "600": "#3A437C", "700": "#2C3263",
        "800": "#1C2149", "900": "#131738", "950": "#0C102B",
    },
    "aether": {
        "50": "#E9FDFA", "100": "#CFFAF4", "200": "#A6F7ED", "300": "#78E6E1",
        "400": "#52D9D6", "500": "#20BCC5", "600": "#0E9AA5", "700": "#097F8C",
        "800": "#07626D", "900": "#05444D",
    },
    "ink": {
        "0": "#FFFFFF", "50": "#F6F7FB", "100": "#EEF0F7", "200": "#D8DBE8",
        "300": "#B3B8CF", "400": "#8C92B0", "500": "#62688A", "600": "#4A5070",
        "700": "#2A2F4A", "800": "#1C2036", "850": "#141729", "900": "#0F1222",
        "950": "#0B0D1A",
    },
    "ember": {"300": "#F6BE7E", "400": "#F0A04B", "600": "#C26A1C", "700": "#9A5114"},
}

# Semantic roles: (light, dark)
ROLES = {
    "background":        ("ink.50",  "ink.950"),
    "surface":           ("ink.0",   "ink.850"),
    "surfaceRaised":     ("ink.100", "ink.800"),
    "border":            ("ink.200", "ink.700"),
    "textPrimary":       ("midnight.950", "ink.100"),
    "textSecondary":     ("ink.600", "ink.300"),
    "textTertiary":      ("ink.500", "ink.400"),
    "accent":            ("aether.700", "aether.400"),
    "onAccent":          ("ink.0",   "midnight.950"),
    "accentContainer":   ("aether.100", "aether.900"),
    "onAccentContainer": ("aether.900", "aether.100"),
    "brandField":        ("midnight.700", "midnight.950"),
    "signal":            ("ember.700", "ember.400"),
}

MANA = {"W": "#F5E8B8", "U": "#85BDDB", "B": "#A8A196", "R": "#DE573D", "G": "#7AAD7A", "C": "#C7C7B8"}
RARITY = {"common": "#9AA0B4", "uncommon": "#B9C7D6", "rare": "#D5AA48", "mythic": "#EE783B"}

# name: (size, lineHeight, weight, tracking, apple TextStyle, material3 role)
TYPE = {
    "display":  (34, 40, 700, -0.4, "largeTitle", "headlineLarge"),
    "title1":   (28, 34, 600, -0.3, "title", "headlineMedium"),
    "title2":   (22, 28, 600, -0.2, "title2", "titleLarge"),
    "title3":   (20, 25, 600, -0.1, "title3", "titleLarge"),
    "headline": (17, 22, 600, 0, "headline", "titleMedium"),
    "body":     (17, 22, 400, 0, "body", "bodyLarge"),
    "callout":  (16, 21, 400, 0, "callout", "bodyLarge"),
    "subhead":  (15, 20, 400, 0, "subheadline", "bodyMedium"),
    "footnote": (13, 18, 400, 0, "footnote", "bodySmall"),
    "caption":  (12, 16, 500, 0.1, "caption", "labelMedium"),
}

SPACE = {"xxs": 2, "xs": 4, "s": 8, "m": 12, "l": 16, "xl": 24, "xxl": 32, "xxxl": 48}
RADIUS = {"xs": 4, "s": 8, "m": 12, "l": 16, "xl": 24, "full": 999}
CARD = {"aspect": "63/88", "cornerRatio": 0.045}
MOTION = {"fast": 150, "base": 250, "slow": 400}


def resolve(ref):
    group, step = ref.split(".")
    return PALETTE[group][step]
