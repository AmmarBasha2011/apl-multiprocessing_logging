"""مولّد تلقائياً — مكتبة multiprocessing_logging لـ APL.

مكتبة multiprocessing_logging للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية multiprocessing_logging، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MULTIPROCESSING_LOGGING_FUNCS = {
    "مولتيبروسيسينج_تسجيل_مولتي_بروسيسينج_هاندلير": "multiprocessing_logging.MultiProcessingHandler",
    "مولتيبروسيسينج_تسجيل_مولتي_بروسيسينج_هاندلير_أغلق": "multiprocessing_logging.MultiProcessingHandler.close",
    "مولتيبروسيسينج_تسجيل_مولتي_بروسيسينج_هاندلير_ضبط_فورماتير": "multiprocessing_logging.MultiProcessingHandler.setFormatter",
    "مولتيبروسيسينج_تسجيل_مولتي_بروسيسينج_هاندلير_يميت": "multiprocessing_logging.MultiProcessingHandler.emit",
    "مولتيبروسيسينج_تسجيل_ونينستال_مب_هاندلير": "multiprocessing_logging.uninstall_mp_handler",
    "مولتيبروسيسينج_تسجيل_ينستال_مب_هاندلير": "multiprocessing_logging.install_mp_handler",
}

MULTIPROCESSING_LOGGING_CONSTS = {
}

IMPORT_MODULES = ['multiprocessing_logging']
IMPORT_CHECK = r"(?<![\w.])(?:multiprocessing_logging)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MULTIPROCESSING_LOGGING_HELP = [
    "# multiprocessing_logging - مكتبة multiprocessing_logging للغة APL",
]

_MULTIPROCESSING_LOGGING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _multiprocessing_logging_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MULTIPROCESSING_LOGGING_CONSTS:
        return MULTIPROCESSING_LOGGING_CONSTS[word]
    if word in MULTIPROCESSING_LOGGING_FUNCS:
        return MULTIPROCESSING_LOGGING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MULTIPROCESSING_LOGGING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MULTIPROCESSING_LOGGING_TOKEN.sub(_multiprocessing_logging_replace, text)
