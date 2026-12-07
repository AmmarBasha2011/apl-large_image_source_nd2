"""مولّد تلقائياً — مكتبة large_image_source_nd2 لـ APL.

مكتبة large_image_source_nd2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية large_image_source_nd2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LARGE_IMAGE_SOURCE_ND2_FUNCS = {
    "لارج_يماج_ساورك_ند_2_ND_2_ملف_تيل_ساورك": "large_image_source_nd2.ND2FileTileSource",
    "لارج_يماج_ساورك_ند_2_ND_2_ملف_تيل_ساورك_جلب_تيل": "large_image_source_nd2.ND2FileTileSource.getTile",
    "لارج_يماج_ساورك_ند_2_ND_2_ملف_تيل_ساورك_جلب_ميتاداتا": "large_image_source_nd2.ND2FileTileSource.getMetadata",
    "لارج_يماج_ساورك_ند_2_ND_2_ملف_تيل_ساورك_جلب_ناتيف_ماجنيفيكاتيون": "large_image_source_nd2.ND2FileTileSource.getNativeMagnification",
    "لارج_يماج_ساورك_ند_2_ND_2_ملف_تيل_ساورك_جلب_ينتيرنال_ميتاداتا": "large_image_source_nd2.ND2FileTileSource.getInternalMetadata",
    "لارج_يماج_ساورك_ند_2_افتح": "large_image_source_nd2.open",
    "لارج_يماج_ساورك_ند_2_ديف_وبج": "large_image_source_nd2.diffObj",
    "لارج_يماج_ساورك_ند_2_كان_اقرأ": "large_image_source_nd2.canRead",
    "لارج_يماج_ساورك_ند_2_ناميدتوبل_إلى_قاموس": "large_image_source_nd2.namedtupleToDict",
}

LARGE_IMAGE_SOURCE_ND2_CONSTS = {
    "لارج_يماج_ساورك_ند_2_TILE_فورمات_NUMPY": "large_image_source_nd2.TILE_FORMAT_NUMPY",
}

IMPORT_MODULES = ['large_image_source_nd2']
IMPORT_CHECK = r"(?<![\w.])(?:large_image_source_nd2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LARGE_IMAGE_SOURCE_ND2_HELP = [
    "# large_image_source_nd2 - مكتبة large_image_source_nd2 للغة APL",
]

_LARGE_IMAGE_SOURCE_ND2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _large_image_source_nd2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LARGE_IMAGE_SOURCE_ND2_CONSTS:
        return LARGE_IMAGE_SOURCE_ND2_CONSTS[word]
    if word in LARGE_IMAGE_SOURCE_ND2_FUNCS:
        return LARGE_IMAGE_SOURCE_ND2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LARGE_IMAGE_SOURCE_ND2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LARGE_IMAGE_SOURCE_ND2_TOKEN.sub(_large_image_source_nd2_replace, text)
