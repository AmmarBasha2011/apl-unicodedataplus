"""مولّد تلقائياً — مكتبة unicodedataplus لـ APL.

مكتبة unicodedataplus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unicodedataplus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICODEDATAPLUS_FUNCS = {
    "ونيكوديداتابلوس_UCD": "unicodedataplus.UCD",
    "ونيكوديداتابلوس_UCD_إجمالي_ستروكيس": "unicodedataplus.UCD.total_strokes",
    "ونيكوديداتابلوس_UCD_اج": "unicodedataplus.UCD.age",
    "ونيكوديداتابلوس_UCD_اسم": "unicodedataplus.UCD.name",
    "ونيكوديداتابلوس_UCD_بلوك": "unicodedataplus.UCD.block",
    "ونيكوديداتابلوس_UCD_بيديريكتيونال": "unicodedataplus.UCD.bidirectional",
    "ونيكوديداتابلوس_UCD_جرافيم_كلوستير_بريك": "unicodedataplus.UCD.grapheme_cluster_break",
    "ونيكوديداتابلوس_UCD_ديجيت": "unicodedataplus.UCD.digit",
    "ونيكوديداتابلوس_UCD_ديسيمال": "unicodedataplus.UCD.decimal",
    "ونيكوديداتابلوس_UCD_ديكومبوسيتيون": "unicodedataplus.UCD.decomposition",
    "ونيكوديداتابلوس_UCD_سطر_بريك": "unicodedataplus.UCD.line_break",
    "ونيكوديداتابلوس_UCD_سكريبت": "unicodedataplus.UCD.script",
    "ونيكوديداتابلوس_UCD_سكريبت_يكستينسيونس": "unicodedataplus.UCD.script_extensions",
    "ونيكوديداتابلوس_UCD_سينتينك_بريك": "unicodedataplus.UCD.sentence_break",
    "ونيكوديداتابلوس_UCD_فيرتيكال_ورينتاتيون": "unicodedataplus.UCD.vertical_orientation",
    "ونيكوديداتابلوس_UCD_كاتيجوري": "unicodedataplus.UCD.category",
    "ونيكوديداتابلوس_UCD_كلمة_بريك": "unicodedataplus.UCD.word_break",
    "ونيكوديداتابلوس_UCD_كومبينينج": "unicodedataplus.UCD.combining",
    "ونيكوديداتابلوس_UCD_لوكوب": "unicodedataplus.UCD.lookup",
    "ونيكوديداتابلوس_UCD_ميروريد": "unicodedataplus.UCD.mirrored",
    "ونيكوديداتابلوس_UCD_نورماليز": "unicodedataplus.UCD.normalize",
    "ونيكوديداتابلوس_UCD_نوميريك": "unicodedataplus.UCD.numeric",
    "ونيكوديداتابلوس_UCD_هل_نورماليزيد": "unicodedataplus.UCD.is_normalized",
    "ونيكوديداتابلوس_UCD_هل_يكستينديد_بيكتوجرافيك": "unicodedataplus.UCD.is_extended_pictographic",
    "ونيكوديداتابلوس_UCD_هل_يموجي": "unicodedataplus.UCD.is_emoji",
    "ونيكوديداتابلوس_UCD_هل_يموجي_بريسينتاتيون": "unicodedataplus.UCD.is_emoji_presentation",
    "ونيكوديداتابلوس_UCD_هل_يموجي_كومبونينت": "unicodedataplus.UCD.is_emoji_component",
    "ونيكوديداتابلوس_UCD_هل_يموجي_موديفير": "unicodedataplus.UCD.is_emoji_modifier",
    "ونيكوديداتابلوس_UCD_هل_يموجي_موديفير_أساس": "unicodedataplus.UCD.is_emoji_modifier_base",
    "ونيكوديداتابلوس_UCD_يست_اسيان_ويدث": "unicodedataplus.UCD.east_asian_width",
    "ونيكوديداتابلوس_UCD_ينديك_بوسيتيونال_كاتيجوري": "unicodedataplus.UCD.indic_positional_category",
    "ونيكوديداتابلوس_UCD_ينديك_سيلابيك_كاتيجوري": "unicodedataplus.UCD.indic_syllabic_category",
    "ونيكوديداتابلوس_UCD_ينديك_كونجونكت_بريك": "unicodedataplus.UCD.indic_conjunct_break",
    "ونيكوديداتابلوس_إجمالي_ستروكيس": "unicodedataplus.total_strokes",
    "ونيكوديداتابلوس_اج": "unicodedataplus.age",
    "ونيكوديداتابلوس_اسم": "unicodedataplus.name",
    "ونيكوديداتابلوس_بلوك": "unicodedataplus.block",
    "ونيكوديداتابلوس_بيديريكتيونال": "unicodedataplus.bidirectional",
    "ونيكوديداتابلوس_جرافيم_كلوستير_بريك": "unicodedataplus.grapheme_cluster_break",
    "ونيكوديداتابلوس_ديجيت": "unicodedataplus.digit",
    "ونيكوديداتابلوس_ديسيمال": "unicodedataplus.decimal",
    "ونيكوديداتابلوس_ديكومبوسيتيون": "unicodedataplus.decomposition",
    "ونيكوديداتابلوس_سطر_بريك": "unicodedataplus.line_break",
    "ونيكوديداتابلوس_سكريبت": "unicodedataplus.script",
    "ونيكوديداتابلوس_سكريبت_يكستينسيونس": "unicodedataplus.script_extensions",
    "ونيكوديداتابلوس_سينتينك_بريك": "unicodedataplus.sentence_break",
    "ونيكوديداتابلوس_فيرتيكال_ورينتاتيون": "unicodedataplus.vertical_orientation",
    "ونيكوديداتابلوس_كاتيجوري": "unicodedataplus.category",
    "ونيكوديداتابلوس_كلمة_بريك": "unicodedataplus.word_break",
    "ونيكوديداتابلوس_كومبينينج": "unicodedataplus.combining",
    "ونيكوديداتابلوس_لوكوب": "unicodedataplus.lookup",
    "ونيكوديداتابلوس_ميروريد": "unicodedataplus.mirrored",
    "ونيكوديداتابلوس_نورماليز": "unicodedataplus.normalize",
    "ونيكوديداتابلوس_نوميريك": "unicodedataplus.numeric",
    "ونيكوديداتابلوس_هل_نورماليزيد": "unicodedataplus.is_normalized",
    "ونيكوديداتابلوس_هل_يكستينديد_بيكتوجرافيك": "unicodedataplus.is_extended_pictographic",
    "ونيكوديداتابلوس_هل_يموجي": "unicodedataplus.is_emoji",
    "ونيكوديداتابلوس_هل_يموجي_بريسينتاتيون": "unicodedataplus.is_emoji_presentation",
    "ونيكوديداتابلوس_هل_يموجي_كومبونينت": "unicodedataplus.is_emoji_component",
    "ونيكوديداتابلوس_هل_يموجي_موديفير": "unicodedataplus.is_emoji_modifier",
    "ونيكوديداتابلوس_هل_يموجي_موديفير_أساس": "unicodedataplus.is_emoji_modifier_base",
    "ونيكوديداتابلوس_يست_اسيان_ويدث": "unicodedataplus.east_asian_width",
    "ونيكوديداتابلوس_ينديك_بوسيتيونال_كاتيجوري": "unicodedataplus.indic_positional_category",
    "ونيكوديداتابلوس_ينديك_سيلابيك_كاتيجوري": "unicodedataplus.indic_syllabic_category",
    "ونيكوديداتابلوس_ينديك_كونجونكت_بريك": "unicodedataplus.indic_conjunct_break",
}

UNICODEDATAPLUS_CONSTS = {
}

IMPORT_MODULES = ['unicodedataplus']
IMPORT_CHECK = r"(?<![\w.])(?:unicodedataplus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICODEDATAPLUS_HELP = [
    "# unicodedataplus - مكتبة unicodedataplus للغة APL",
]

_UNICODEDATAPLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unicodedataplus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNICODEDATAPLUS_CONSTS:
        return UNICODEDATAPLUS_CONSTS[word]
    if word in UNICODEDATAPLUS_FUNCS:
        return UNICODEDATAPLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNICODEDATAPLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNICODEDATAPLUS_TOKEN.sub(_unicodedataplus_replace, text)
