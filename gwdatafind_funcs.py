"""مولّد تلقائياً — مكتبة gwdatafind لـ APL.

مكتبة gwdatafind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gwdatafind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GWDATAFIND_FUNCS = {
    "جوداتافيند_ابي_ف_1_بينج_مسار": "gwdatafind.api.v1.ping_path",
    "جوداتافيند_ابي_ف_1_جد_أنواع_مسار": "gwdatafind.api.v1.find_types_path",
    "جوداتافيند_ابي_ف_1_جد_تيميس_مسار": "gwdatafind.api.v1.find_times_path",
    "جوداتافيند_ابي_ف_1_جد_لاتيست_مسار": "gwdatafind.api.v1.find_latest_path",
    "جوداتافيند_ابي_ف_1_جد_وبسيرفاتوريس_مسار": "gwdatafind.api.v1.find_observatories_path",
    "جوداتافيند_ابي_ف_1_جد_ورل_مسار": "gwdatafind.api.v1.find_url_path",
    "جوداتافيند_ابي_ف_1_جد_ورلس_مسار": "gwdatafind.api.v1.find_urls_path",
    "جوداتافيند_ابي_كومون_فيرسيون_مسار": "gwdatafind.api.common.version_path",
    "جوداتافيند_ابي_لدر_بينج_مسار": "gwdatafind.api.ldr.ping_path",
    "جوداتافيند_ابي_لدر_جد_أنواع_مسار": "gwdatafind.api.ldr.find_types_path",
    "جوداتافيند_ابي_لدر_جد_تيميس_مسار": "gwdatafind.api.ldr.find_times_path",
    "جوداتافيند_ابي_لدر_جد_لاتيست_مسار": "gwdatafind.api.ldr.find_latest_path",
    "جوداتافيند_ابي_لدر_جد_وبسيرفاتوريس_مسار": "gwdatafind.api.ldr.find_observatories_path",
    "جوداتافيند_ابي_لدر_جد_ورل_مسار": "gwdatafind.api.ldr.find_url_path",
    "جوداتافيند_ابي_لدر_جد_ورلس_مسار": "gwdatafind.api.ldr.find_urls_path",
    "جوداتافيند_وتيلس_جد_كريدينتيال": "gwdatafind.utils.find_credential",
    "جوداتافيند_وتيلس_جلب_افتراضي_هوست": "gwdatafind.utils.get_default_host",
    "جوداتافيند_وتيلس_فاليدات_بروكسي": "gwdatafind.utils.validate_proxy",
    "جوداتافيند_وتيلس_فيلينام_ميتاداتا": "gwdatafind.utils.filename_metadata",
    "جوداتافيند_وتيلس_ملف_سيجمينت": "gwdatafind.utils.file_segment",
    "جوداتافيند_وي_بينج": "gwdatafind.ui.ping",
    "جوداتافيند_وي_جد_أنواع": "gwdatafind.ui.find_types",
    "جوداتافيند_وي_جد_تيميس": "gwdatafind.ui.find_times",
    "جوداتافيند_وي_جد_لاتيست": "gwdatafind.ui.find_latest",
    "جوداتافيند_وي_جد_وبسيرفاتوريس": "gwdatafind.ui.find_observatories",
    "جوداتافيند_وي_جد_ورل": "gwdatafind.ui.find_url",
    "جوداتافيند_وي_جد_ورلس": "gwdatafind.ui.find_urls",
    "جوداتافيند_وي_جلب_جسون": "gwdatafind.ui.get_json",
    "جوداتافيند_يو_ذاكرة_مؤقتة": "gwdatafind.io.Cache",
    "جوداتافيند_يو_ذاكرة_مؤقتة_اكتب": "gwdatafind.io.Cache.write",
    "جوداتافيند_يو_لال_ذاكرة_مؤقتة_ينتري": "gwdatafind.io.LalCacheEntry",
    "جوداتافيند_يو_لال_ذاكرة_مؤقتة_ينتري_فروم_ورل": "gwdatafind.io.LalCacheEntry.from_url",
    "جوداتافيند_يو_وميجا_ذاكرة_مؤقتة_ينتري": "gwdatafind.io.OmegaCacheEntry",
}

GWDATAFIND_CONSTS = {
    "جوداتافيند_ابي_افتراضي_API": "gwdatafind.api.DEFAULT_API",
    "جوداتافيند_ابي_ف_1_افتراضي_EXT": "gwdatafind.api.v1.DEFAULT_EXT",
    "جوداتافيند_ابي_ف_1_افتراضي_سيرفيك_بريفيكس": "gwdatafind.api.v1.DEFAULT_SERVICE_PREFIX",
    "جوداتافيند_ابي_لدر_افتراضي_EXT": "gwdatafind.api.ldr.DEFAULT_EXT",
    "جوداتافيند_ابي_لدر_افتراضي_سيرفيك_بريفيكس": "gwdatafind.api.ldr.DEFAULT_SERVICE_PREFIX",
    "جوداتافيند_وي_افتراضي_API": "gwdatafind.ui.DEFAULT_API",
    "جوداتافيند_وي_افتراضي_EXT": "gwdatafind.ui.DEFAULT_EXT",
}

IMPORT_MODULES = ['gwdatafind', 'gwdatafind.api', 'gwdatafind.api.common', 'gwdatafind.api.ldr', 'gwdatafind.api.v1', 'gwdatafind.io', 'gwdatafind.ui', 'gwdatafind.utils']
IMPORT_CHECK = r"(?<![\w.])(?:gwdatafind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GWDATAFIND_HELP = [
    "# gwdatafind - مكتبة gwdatafind للغة APL",
]

_GWDATAFIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gwdatafind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GWDATAFIND_CONSTS:
        return GWDATAFIND_CONSTS[word]
    if word in GWDATAFIND_FUNCS:
        return GWDATAFIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GWDATAFIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GWDATAFIND_TOKEN.sub(_gwdatafind_replace, text)
