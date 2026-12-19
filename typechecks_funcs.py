"""مولّد تلقائياً — مكتبة typechecks لـ APL.

مكتبة typechecks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typechecks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPECHECKS_FUNCS = {
    "تايب_تشيكس_ريكوير_نص": "typechecks.require_string",
    "تايب_تشيكس_ريكوير_يتيرابل_من": "typechecks.require_iterable_of",
    "تايب_تشيكس_ريكوير_ينتيجير": "typechecks.require_integer",
    "تايب_تشيكس_ريكوير_ينستانك": "typechecks.require_instance",
    "تايب_تشيكس_هل_نص": "typechecks.is_string",
    "تايب_تشيكس_هل_ينتيجير": "typechecks.is_integer",
}

TYPECHECKS_CONSTS = {
}

IMPORT_MODULES = ['typechecks']
IMPORT_CHECK = r"(?<![\w.])(?:typechecks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPECHECKS_HELP = [
    "# typechecks - مكتبة typechecks للغة APL",
]

_TYPECHECKS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typechecks_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPECHECKS_CONSTS:
        return TYPECHECKS_CONSTS[word]
    if word in TYPECHECKS_FUNCS:
        return TYPECHECKS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPECHECKS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPECHECKS_TOKEN.sub(_typechecks_replace, text)
