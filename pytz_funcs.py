"""مولّد تلقائياً — مكتبة pytz لـ APL.

المناطق الزمنية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTZ_FUNCS = {
    "بيتي_زد_اسي": "pytz.ascii",
    "بيتي_زد_افتح_ريساورك": "pytz.open_resource",
    "بيتي_زد_تزفيل_بويلد_تزينفو": "pytz.tzfile.build_tzinfo",
    "بيتي_زد_تزينفو_أساس_تز_معلومات": "pytz.tzinfo.BaseTzInfo",
    "بيتي_زد_تزينفو_دست_تز_معلومات": "pytz.tzinfo.DstTzInfo",
    "بيتي_زد_تزينفو_دست_تز_معلومات_تزنام": "pytz.tzinfo.DstTzInfo.tzname",
    "بيتي_زد_تزينفو_دست_تز_معلومات_دست": "pytz.tzinfo.DstTzInfo.dst",
    "بيتي_زد_تزينفو_دست_تز_معلومات_فروموتك": "pytz.tzinfo.DstTzInfo.fromutc",
    "بيتي_زد_تزينفو_دست_تز_معلومات_لوكاليز": "pytz.tzinfo.DstTzInfo.localize",
    "بيتي_زد_تزينفو_دست_تز_معلومات_نورماليز": "pytz.tzinfo.DstTzInfo.normalize",
    "بيتي_زد_تزينفو_دست_تز_معلومات_وتكوفسيت": "pytz.tzinfo.DstTzInfo.utcoffset",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات": "pytz.tzinfo.StaticTzInfo",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_تزنام": "pytz.tzinfo.StaticTzInfo.tzname",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_دست": "pytz.tzinfo.StaticTzInfo.dst",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_فروموتك": "pytz.tzinfo.StaticTzInfo.fromutc",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_لوكاليز": "pytz.tzinfo.StaticTzInfo.localize",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_نورماليز": "pytz.tzinfo.StaticTzInfo.normalize",
    "بيتي_زد_تزينفو_ستاتيك_تز_معلومات_وتكوفسيت": "pytz.tzinfo.StaticTzInfo.utcoffset",
    "بيتي_زد_تزينفو_ميموريزيد_تاريخ_ووقت": "pytz.tzinfo.memorized_datetime",
    "بيتي_زد_تزينفو_ميموريزيد_تينفو": "pytz.tzinfo.memorized_ttinfo",
    "بيتي_زد_تزينفو_ميموريزيد_فرق_زمني": "pytz.tzinfo.memorized_timedelta",
    "بيتي_زد_تزينفو_ونبيكلير": "pytz.tzinfo.unpickler",
    "بيتي_زد_تيميزون": "pytz.timezone",
    "بيتي_زد_ثابت_وفسيت": "pytz.FixedOffset",
    "بيتي_زد_ريساورك_يكسيستس": "pytz.resource_exists",
    "بيتي_زد_ريفيرينك_US_وقت_زون": "pytz.reference.USTimeZone",
    "بيتي_زد_ريفيرينك_US_وقت_زون_تزنام": "pytz.reference.USTimeZone.tzname",
    "بيتي_زد_ريفيرينك_US_وقت_زون_دست": "pytz.reference.USTimeZone.dst",
    "بيتي_زد_ريفيرينك_US_وقت_زون_وتكوفسيت": "pytz.reference.USTimeZone.utcoffset",
    "بيتي_زد_ريفيرينك_أول_سوندي_عند_ور_بعد": "pytz.reference.first_sunday_on_or_after",
    "بيتي_زد_ريفيرينك_ثابت_وفسيت": "pytz.reference.FixedOffset",
    "بيتي_زد_ريفيرينك_ثابت_وفسيت_تزنام": "pytz.reference.FixedOffset.tzname",
    "بيتي_زد_ريفيرينك_ثابت_وفسيت_دست": "pytz.reference.FixedOffset.dst",
    "بيتي_زد_ريفيرينك_ثابت_وفسيت_وتكوفسيت": "pytz.reference.FixedOffset.utcoffset",
    "بيتي_زد_ريفيرينك_لوكال_تيميزون": "pytz.reference.LocalTimezone",
    "بيتي_زد_ريفيرينك_لوكال_تيميزون_تزنام": "pytz.reference.LocalTimezone.tzname",
    "بيتي_زد_ريفيرينك_لوكال_تيميزون_دست": "pytz.reference.LocalTimezone.dst",
    "بيتي_زد_ريفيرينك_لوكال_تيميزون_وتكوفسيت": "pytz.reference.LocalTimezone.utcoffset",
    "بيتي_زد_كسول_كسول_ضبط": "pytz.lazy.LazySet",
    "بيتي_زد_كسول_كسول_قائمة": "pytz.lazy.LazyList",
    "بيتي_زد_كسول_كسول_قاموس": "pytz.lazy.LazyDict",
    "بيتي_زد_كسول_كسول_قاموس_مفاتيح": "pytz.lazy.LazyDict.keys",
    "بيتي_زد_يكسيبتيونس_امبيجواوس_وقت_خطأ": "pytz.exceptions.AmbiguousTimeError",
    "بيتي_زد_يكسيبتيونس_خطأ": "pytz.exceptions.Error",
    "بيتي_زد_يكسيبتيونس_نون_يكسيستينت_وقت_خطأ": "pytz.exceptions.NonExistentTimeError",
    "بيتي_زد_يكسيبتيونس_ونكنون_وقت_زون_خطأ": "pytz.exceptions.UnknownTimeZoneError",
    "بيتي_زد_يكسيبتيونس_ينفاليد_وقت_خطأ": "pytz.exceptions.InvalidTimeError",
}

PYTZ_CONSTS = {
    "بيتي_زد_OLSEN_فيرسيون": "pytz.OLSEN_VERSION",
    "بيتي_زد_OLSON_فيرسيون": "pytz.OLSON_VERSION",
    "بيتي_زد_فيرسيون": "pytz.VERSION",
}

IMPORT_MODULES = ['pytz', 'pytz.exceptions', 'pytz.lazy', 'pytz.reference', 'pytz.tzfile', 'pytz.tzinfo']
IMPORT_CHECK = r"(?<![\w.])(?:pytz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTZ_HELP = [
    "# pytz - المناطق الزمنية",
]

_PYTZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTZ_CONSTS:
        return PYTZ_CONSTS[word]
    if word in PYTZ_FUNCS:
        return PYTZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTZ_TOKEN.sub(_pytz_replace, text)
