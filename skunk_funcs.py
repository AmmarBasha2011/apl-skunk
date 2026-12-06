"""مولّد تلقائياً — مكتبة skunk لـ APL.

مكتبة skunk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية skunk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SKUNK_FUNCS = {
    "سكونك_أدرج": "skunk.insert",
    "سكونك_بلتسفج": "skunk.pltsvg",
    "سكونك_بوكس": "skunk.Box",
    "سكونك_بوكس_ضبط": "skunk.Box.set",
    "سكونك_ديسبلي": "skunk.display",
    "سكونك_كونيكت": "skunk.connect",
    "سكونك_لياوت_سفجس": "skunk.layout_svgs",
    "سكونك_يماج_بوكس": "skunk.ImageBox",
    "سكونك_يماج_بوكس_ضبط": "skunk.ImageBox.set",
}

SKUNK_CONSTS = {
}

IMPORT_MODULES = ['skunk']
IMPORT_CHECK = r"(?<![\w.])(?:skunk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SKUNK_HELP = [
    "# skunk - مكتبة skunk للغة APL",
]

_SKUNK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _skunk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SKUNK_CONSTS:
        return SKUNK_CONSTS[word]
    if word in SKUNK_FUNCS:
        return SKUNK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SKUNK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SKUNK_TOKEN.sub(_skunk_replace, text)
