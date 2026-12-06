"""مولّد تلقائياً — مكتبة commented_configparser لـ APL.

مكتبة commentedconfigparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية commentedconfigparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMMENTED_CONFIGPARSER_FUNCS = {
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_كومينتيد_إعداد_بارسير": "commentedconfigparser.commentedconfigparser.CommentedConfigParser",
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_كومينتيد_إعداد_بارسير_اقرأ": "commentedconfigparser.commentedconfigparser.CommentedConfigParser.read",
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_كومينتيد_إعداد_بارسير_اقرأ_ملف": "commentedconfigparser.commentedconfigparser.CommentedConfigParser.read_file",
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_كومينتيد_إعداد_بارسير_اكتب": "commentedconfigparser.commentedconfigparser.CommentedConfigParser.write",
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_كومينتيد_إعداد_بارسير_وبتيونكسفورم": "commentedconfigparser.commentedconfigparser.CommentedConfigParser.optionxform",
}

COMMENTED_CONFIGPARSER_CONSTS = {
    "كومينتيدكونفيجبارسير_كومينتيدكونفيجبارسير_TYPE_تشيكينج": "commentedconfigparser.commentedconfigparser.TYPE_CHECKING",
}

IMPORT_MODULES = ['commentedconfigparser', 'commentedconfigparser.commentedconfigparser']
IMPORT_CHECK = r"(?<![\w.])(?:commentedconfigparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMMENTED_CONFIGPARSER_HELP = [
    "# commented_configparser - مكتبة commentedconfigparser للغة APL",
]

_COMMENTED_CONFIGPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _commented_configparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMMENTED_CONFIGPARSER_CONSTS:
        return COMMENTED_CONFIGPARSER_CONSTS[word]
    if word in COMMENTED_CONFIGPARSER_FUNCS:
        return COMMENTED_CONFIGPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMMENTED_CONFIGPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMMENTED_CONFIGPARSER_TOKEN.sub(_commented_configparser_replace, text)
