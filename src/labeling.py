"""AAA vs Indie labelling for Steam games.

Definition (main): a game is AAA if ANY of its publishers matches the list
below (case-insensitive, substring match on the normalised name). Everything
else is Indie. Cross-check: the Steam "Indie" tag / genre.
Limits (put in README): the list is hand-made and not exhaustive; "AA" studios
and self-published games from big studios are not separated.
"""
import re

AAA_PUBLISHERS = [
    "electronic arts", "ea games", "ea sports", "ubisoft", "activision", "blizzard",
    "bethesda", "zenimax", "square enix", "capcom", "sega", "bandai namco",
    "take-two", "2k", "rockstar", "warner bros", "wb games", "cd projekt",
    "konami", "koei tecmo", "microsoft", "xbox game studios", "sony interactive",
    "playstation", "valve", "embracer", "deep silver", "thq nordic", "focus entertainment",
    "paradox interactive", "bungie", "riot games", "epic games", "nexon", "tencent",
    "netease", "nintendo", "gearbox", "firaxis", "feral interactive",
]


def _norm(s):
    return re.sub(r"\s+", " ", str(s).lower()).strip()


def is_aaa_publisher(publishers) -> bool:
    """publishers: a string like 'Ubisoft,Ubisoft Montreal' or a list."""
    if publishers is None or (isinstance(publishers, float)):
        return False
    parts = publishers if isinstance(publishers, (list, tuple)) else str(publishers).split(",")
    names = [_norm(p) for p in parts]
    return any(a in n for n in names for a in AAA_PUBLISHERS)


def has_indie_tag(*text_fields) -> bool:
    """True if 'indie' appears in genres / categories / tags text."""
    return any("indie" in _norm(t) for t in text_fields if isinstance(t, str))


def label_group(publishers) -> str:
    return "AAA" if is_aaa_publisher(publishers) else "Indie"
