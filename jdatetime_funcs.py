"""مولّد تلقائياً — مكتبة jdatetime لـ APL.

مكتبة jdatetime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jdatetime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JDATETIME_FUNCS = {
    "جداتيتيم_تاريخ": "jdatetime.date",
    "جداتيتيم_تاريخ_اسلوكال": "jdatetime.date.aslocale",
    "جداتيتيم_تاريخ_توجريجوريان": "jdatetime.date.togregorian",
    "جداتيتيم_تاريخ_تودي": "jdatetime.date.today",
    "جداتيتيم_تاريخ_توردينال": "jdatetime.date.toordinal",
    "جداتيتيم_تاريخ_تيميتوبل": "jdatetime.date.timetuple",
    "جداتيتيم_تاريخ_ج_شهر_إلى_نوم": "jdatetime.date.j_month_to_num",
    "جداتيتيم_تاريخ_ج_شهر_شورت_إلى_نوم": "jdatetime.date.j_month_short_to_num",
    "جداتيتيم_تاريخ_ج_شهر_شورت_فا_إلى_نوم": "jdatetime.date.j_month_short_fa_to_num",
    "جداتيتيم_تاريخ_ج_شهر_فا_إلى_نوم": "jdatetime.date.j_month_fa_to_num",
    "جداتيتيم_تاريخ_جمونث": "jdatetime.date.jmonth",
    "جداتيتيم_تاريخ_جمونث_شورت": "jdatetime.date.jmonth_short",
    "جداتيتيم_تاريخ_جويكدي": "jdatetime.date.jweekday",
    "جداتيتيم_تاريخ_جويكدي_شورت": "jdatetime.date.jweekday_short",
    "جداتيتيم_تاريخ_ريبلاك": "jdatetime.date.replace",
    "جداتيتيم_تاريخ_ستربتيم": "jdatetime.date.strptime",
    "جداتيتيم_تاريخ_سترفتيم": "jdatetime.date.strftime",
    "جداتيتيم_تاريخ_فرومتيميستامب": "jdatetime.date.fromtimestamp",
    "جداتيتيم_تاريخ_فرومجريجوريان": "jdatetime.date.fromgregorian",
    "جداتيتيم_تاريخ_فروموردينال": "jdatetime.date.fromordinal",
    "جداتيتيم_تاريخ_فروميسوفورمات": "jdatetime.date.fromisoformat",
    "جداتيتيم_تاريخ_كتيم": "jdatetime.date.ctime",
    "جداتيتيم_تاريخ_ووقت": "jdatetime.datetime",
    "جداتيتيم_تاريخ_ووقت_استيميزون": "jdatetime.datetime.astimezone",
    "جداتيتيم_تاريخ_ووقت_اسلوكال": "jdatetime.datetime.aslocale",
    "جداتيتيم_تاريخ_ووقت_تاريخ": "jdatetime.datetime.date",
    "جداتيتيم_تاريخ_ووقت_تزنام": "jdatetime.datetime.tzname",
    "جداتيتيم_تاريخ_ووقت_توجريجوريان": "jdatetime.datetime.togregorian",
    "جداتيتيم_تاريخ_ووقت_تودي": "jdatetime.datetime.today",
    "جداتيتيم_تاريخ_ووقت_تيميتز": "jdatetime.datetime.timetz",
    "جداتيتيم_تاريخ_ووقت_تيميتوبل": "jdatetime.datetime.timetuple",
    "جداتيتيم_تاريخ_ووقت_تيميستامب": "jdatetime.datetime.timestamp",
    "جداتيتيم_تاريخ_ووقت_دست": "jdatetime.datetime.dst",
    "جداتيتيم_تاريخ_ووقت_ريبلاك": "jdatetime.datetime.replace",
    "جداتيتيم_تاريخ_ووقت_ستربتيم": "jdatetime.datetime.strptime",
    "جداتيتيم_تاريخ_ووقت_فرومتيميستامب": "jdatetime.datetime.fromtimestamp",
    "جداتيتيم_تاريخ_ووقت_فرومجريجوريان": "jdatetime.datetime.fromgregorian",
    "جداتيتيم_تاريخ_ووقت_فروموردينال": "jdatetime.datetime.fromordinal",
    "جداتيتيم_تاريخ_ووقت_فروميسوفورمات": "jdatetime.datetime.fromisoformat",
    "جداتيتيم_تاريخ_ووقت_كتيم": "jdatetime.datetime.ctime",
    "جداتيتيم_تاريخ_ووقت_كومبين": "jdatetime.datetime.combine",
    "جداتيتيم_تاريخ_ووقت_نو": "jdatetime.datetime.now",
    "جداتيتيم_تاريخ_ووقت_وتكتيميتوبل": "jdatetime.datetime.utctimetuple",
    "جداتيتيم_تاريخ_ووقت_وتكفرومتيميستامب": "jdatetime.datetime.utcfromtimestamp",
    "جداتيتيم_تاريخ_ووقت_وتكنو": "jdatetime.datetime.utcnow",
    "جداتيتيم_تاريخ_ووقت_وتكوفسيت": "jdatetime.datetime.utcoffset",
    "جداتيتيم_تاريخ_ووقت_وقت": "jdatetime.datetime.time",
    "جداتيتيم_تاريخ_ووقت_يسوفورمات": "jdatetime.datetime.isoformat",
    "جداتيتيم_تاريخ_ويكدي": "jdatetime.date.weekday",
    "جداتيتيم_تاريخ_ويكنومبير": "jdatetime.date.weeknumber",
    "جداتيتيم_تاريخ_يدي": "jdatetime.date.yday",
    "جداتيتيم_تاريخ_يسليب": "jdatetime.date.isleap",
    "جداتيتيم_تاريخ_يسوفورمات": "jdatetime.date.isoformat",
    "جداتيتيم_تاريخ_يسوكاليندار": "jdatetime.date.isocalendar",
    "جداتيتيم_تاريخ_يسويكدي": "jdatetime.date.isoweekday",
    "جداتيتيم_جلب_لغة": "jdatetime.get_locale",
    "جداتيتيم_ضبط_لغة": "jdatetime.set_locale",
    "جداتيتيم_وقت": "jdatetime.time",
}

JDATETIME_CONSTS = {
    "جداتيتيم_FA_لغة": "jdatetime.FA_LOCALE",
    "جداتيتيم_ماكسير": "jdatetime.MAXYEAR",
    "جداتيتيم_مينير": "jdatetime.MINYEAR",
}

IMPORT_MODULES = ['jdatetime']
IMPORT_CHECK = r"(?<![\w.])(?:jdatetime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JDATETIME_HELP = [
    "# jdatetime - مكتبة jdatetime للغة APL",
]

_JDATETIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jdatetime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JDATETIME_CONSTS:
        return JDATETIME_CONSTS[word]
    if word in JDATETIME_FUNCS:
        return JDATETIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JDATETIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JDATETIME_TOKEN.sub(_jdatetime_replace, text)
