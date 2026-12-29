Last updated: 2026-12-01

# مكتبة pytz للغة APL

المناطق الزمنية. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytz`.

## التثبيت

```
عمار مكتبة تحميل pytz
```

أو من داخل مشروعك:

```apl
استورد pytz
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytz`، فلازم تكون متسطبة:

```
pip install pytz
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 47، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتي_زد_اسي` | `pytz.ascii` | دالة |
| `بيتي_زد_افتح_ريساورك` | `pytz.open_resource` | دالة |
| `بيتي_زد_تزفيل_بويلد_تزينفو` | `pytz.tzfile.build_tzinfo` | دالة |
| `بيتي_زد_تزينفو_أساس_تز_معلومات` | `pytz.tzinfo.BaseTzInfo` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات` | `pytz.tzinfo.DstTzInfo` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_تزنام` | `pytz.tzinfo.DstTzInfo.tzname` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_دست` | `pytz.tzinfo.DstTzInfo.dst` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_فروموتك` | `pytz.tzinfo.DstTzInfo.fromutc` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_لوكاليز` | `pytz.tzinfo.DstTzInfo.localize` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_نورماليز` | `pytz.tzinfo.DstTzInfo.normalize` | دالة |
| `بيتي_زد_تزينفو_دست_تز_معلومات_وتكوفسيت` | `pytz.tzinfo.DstTzInfo.utcoffset` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات` | `pytz.tzinfo.StaticTzInfo` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_تزنام` | `pytz.tzinfo.StaticTzInfo.tzname` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_دست` | `pytz.tzinfo.StaticTzInfo.dst` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_فروموتك` | `pytz.tzinfo.StaticTzInfo.fromutc` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_لوكاليز` | `pytz.tzinfo.StaticTzInfo.localize` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_نورماليز` | `pytz.tzinfo.StaticTzInfo.normalize` | دالة |
| `بيتي_زد_تزينفو_ستاتيك_تز_معلومات_وتكوفسيت` | `pytz.tzinfo.StaticTzInfo.utcoffset` | دالة |
| `بيتي_زد_تزينفو_ميموريزيد_تاريخ_ووقت` | `pytz.tzinfo.memorized_datetime` | دالة |
| `بيتي_زد_تزينفو_ميموريزيد_تينفو` | `pytz.tzinfo.memorized_ttinfo` | دالة |
| `بيتي_زد_تزينفو_ميموريزيد_فرق_زمني` | `pytz.tzinfo.memorized_timedelta` | دالة |
| `بيتي_زد_تزينفو_ونبيكلير` | `pytz.tzinfo.unpickler` | دالة |
| `بيتي_زد_تيميزون` | `pytz.timezone` | دالة |
| `بيتي_زد_ثابت_وفسيت` | `pytz.FixedOffset` | دالة |
| `بيتي_زد_ريساورك_يكسيستس` | `pytz.resource_exists` | دالة |
| `بيتي_زد_ريفيرينك_US_وقت_زون` | `pytz.reference.USTimeZone` | دالة |
| `بيتي_زد_ريفيرينك_US_وقت_زون_تزنام` | `pytz.reference.USTimeZone.tzname` | دالة |
| `بيتي_زد_ريفيرينك_US_وقت_زون_دست` | `pytz.reference.USTimeZone.dst` | دالة |
| `بيتي_زد_ريفيرينك_US_وقت_زون_وتكوفسيت` | `pytz.reference.USTimeZone.utcoffset` | دالة |
| `بيتي_زد_ريفيرينك_أول_سوندي_عند_ور_بعد` | `pytz.reference.first_sunday_on_or_after` | دالة |
| `بيتي_زد_ريفيرينك_ثابت_وفسيت` | `pytz.reference.FixedOffset` | دالة |
| `بيتي_زد_ريفيرينك_ثابت_وفسيت_تزنام` | `pytz.reference.FixedOffset.tzname` | دالة |
| `بيتي_زد_ريفيرينك_ثابت_وفسيت_دست` | `pytz.reference.FixedOffset.dst` | دالة |
| `بيتي_زد_ريفيرينك_ثابت_وفسيت_وتكوفسيت` | `pytz.reference.FixedOffset.utcoffset` | دالة |
| `بيتي_زد_ريفيرينك_لوكال_تيميزون` | `pytz.reference.LocalTimezone` | دالة |
| `بيتي_زد_ريفيرينك_لوكال_تيميزون_تزنام` | `pytz.reference.LocalTimezone.tzname` | دالة |
| `بيتي_زد_ريفيرينك_لوكال_تيميزون_دست` | `pytz.reference.LocalTimezone.dst` | دالة |
| `بيتي_زد_ريفيرينك_لوكال_تيميزون_وتكوفسيت` | `pytz.reference.LocalTimezone.utcoffset` | دالة |
| `بيتي_زد_كسول_كسول_ضبط` | `pytz.lazy.LazySet` | دالة |
| `بيتي_زد_كسول_كسول_قائمة` | `pytz.lazy.LazyList` | دالة |
| `بيتي_زد_كسول_كسول_قاموس` | `pytz.lazy.LazyDict` | دالة |
| `بيتي_زد_كسول_كسول_قاموس_مفاتيح` | `pytz.lazy.LazyDict.keys` | دالة |
| `بيتي_زد_يكسيبتيونس_امبيجواوس_وقت_خطأ` | `pytz.exceptions.AmbiguousTimeError` | دالة |
| `بيتي_زد_يكسيبتيونس_خطأ` | `pytz.exceptions.Error` | دالة |
| `بيتي_زد_يكسيبتيونس_نون_يكسيستينت_وقت_خطأ` | `pytz.exceptions.NonExistentTimeError` | دالة |
| `بيتي_زد_يكسيبتيونس_ونكنون_وقت_زون_خطأ` | `pytz.exceptions.UnknownTimeZoneError` | دالة |
| `بيتي_زد_يكسيبتيونس_ينفاليد_وقت_خطأ` | `pytz.exceptions.InvalidTimeError` | دالة |
| `بيتي_زد_OLSEN_فيرسيون` | `pytz.OLSEN_VERSION` | ثابت |
| `بيتي_زد_OLSON_فيرسيون` | `pytz.OLSON_VERSION` | ثابت |
| `بيتي_زد_فيرسيون` | `pytz.VERSION` | ثابت |
