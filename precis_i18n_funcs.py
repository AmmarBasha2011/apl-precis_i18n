"""مولّد تلقائياً — مكتبة precis_i18n لـ APL.

مكتبة precis_i18n للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية precis_i18n، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PRECIS_I18N_FUNCS = {
    "بريسيس_تعريب_باسيكلاس_أساس_كلاس": "precis_i18n.baseclass.BaseClass",
    "بريسيس_تعريب_باسيكلاس_أساس_كلاس_ينفورك": "precis_i18n.baseclass.BaseClass.enforce",
    "بريسيس_تعريب_باسيكلاس_ريس_خطأ": "precis_i18n.baseclass.raise_error",
    "بريسيس_تعريب_باسيكلاس_فري_فورم_كلاس": "precis_i18n.baseclass.FreeFormClass",
    "بريسيس_تعريب_باسيكلاس_يدينتيفير_كلاس": "precis_i18n.baseclass.IdentifierClass",
    "بريسيس_تعريب_بروفيل_بروفيل": "precis_i18n.profile.Profile",
    "بريسيس_تعريب_بروفيل_بروفيل_ابلي_فيف_روليس": "precis_i18n.profile.Profile.apply_five_rules",
    "بريسيس_تعريب_بروفيل_بروفيل_اديتيونال_مابينج_رول": "precis_i18n.profile.Profile.additional_mapping_rule",
    "بريسيس_تعريب_بروفيل_بروفيل_ديريكتيوناليتي_رول": "precis_i18n.profile.Profile.directionality_rule",
    "بريسيس_تعريب_بروفيل_بروفيل_كاس_مابينج_رول": "precis_i18n.profile.Profile.case_mapping_rule",
    "بريسيس_تعريب_بروفيل_بروفيل_نورماليزاتيون_رول": "precis_i18n.profile.Profile.normalization_rule",
    "بريسيس_تعريب_بروفيل_بروفيل_ويدث_مابينج_رول": "precis_i18n.profile.Profile.width_mapping_rule",
    "بريسيس_تعريب_بروفيل_بروفيل_يديمبوتينك_تشيك": "precis_i18n.profile.Profile.idempotence_check",
    "بريسيس_تعريب_بروفيل_بروفيل_ينفورك": "precis_i18n.profile.Profile.enforce",
    "بريسيس_تعريب_بروفيل_نيكنام": "precis_i18n.profile.Nickname",
    "بريسيس_تعريب_بروفيل_نيكنام_اديتيونال_مابينج_رول": "precis_i18n.profile.Nickname.additional_mapping_rule",
    "بريسيس_تعريب_بروفيل_نيكنام_نورماليزاتيون_رول": "precis_i18n.profile.Nickname.normalization_rule",
    "بريسيس_تعريب_بروفيل_وباكوي_نص": "precis_i18n.profile.OpaqueString",
    "بريسيس_تعريب_بروفيل_وباكوي_نص_اديتيونال_مابينج_رول": "precis_i18n.profile.OpaqueString.additional_mapping_rule",
    "بريسيس_تعريب_بروفيل_وسيرنام": "precis_i18n.profile.Username",
    "بريسيس_تعريب_بروفيل_وسيرنام_ديريكتيوناليتي_رول": "precis_i18n.profile.Username.directionality_rule",
    "بريسيس_تعريب_بروفيل_وسيرنام_ويدث_مابينج_رول": "precis_i18n.profile.Username.width_mapping_rule",
    "بريسيس_تعريب_بيدي_بيدي_رول": "precis_i18n.bidi.bidi_rule",
    "بريسيس_تعريب_بيدي_يملك_رتل": "precis_i18n.bidi.has_rtl",
    "بريسيس_تعريب_ديريفيد_باكوارد_كومباتيبل": "precis_i18n.derived.backward_compatible",
    "بريسيس_تعريب_ديريفيد_ديريفيد_بروبيرتي": "precis_i18n.derived.derived_property",
    "بريسيس_تعريب_ديريفيد_يكسيبتيونس": "precis_i18n.derived.exceptions",
    "بريسيس_تعريب_ديريفيد_ين_اربط_كونترول": "precis_i18n.derived.in_join_control",
    "بريسيس_تعريب_ديريفيد_ين_اسي_7": "precis_i18n.derived.in_ascii7",
    "بريسيس_تعريب_ديريفيد_ين_باكوارد_كومباتيبل": "precis_i18n.derived.in_backward_compatible",
    "بريسيس_تعريب_ديريفيد_ين_بريسيس_يجنورابل_بروبيرتيس": "precis_i18n.derived.in_precis_ignorable_properties",
    "بريسيس_تعريب_ديريفيد_ين_بونكتواتيون": "precis_i18n.derived.in_punctuation",
    "بريسيس_تعريب_ديريفيد_ين_سباسيس": "precis_i18n.derived.in_spaces",
    "بريسيس_تعريب_ديريفيد_ين_سيمبولس": "precis_i18n.derived.in_symbols",
    "بريسيس_تعريب_ديريفيد_ين_كونترولس": "precis_i18n.derived.in_controls",
    "بريسيس_تعريب_ديريفيد_ين_ليتير_ديجيتس": "precis_i18n.derived.in_letter_digits",
    "بريسيس_تعريب_ديريفيد_ين_وثير_ليتير_ديجيتس": "precis_i18n.derived.in_other_letter_digits",
    "بريسيس_تعريب_ديريفيد_ين_ولد_هانجول_جامو": "precis_i18n.derived.in_old_hangul_jamo",
    "بريسيس_تعريب_ديريفيد_ين_وناسيجنيد": "precis_i18n.derived.in_unassigned",
    "بريسيس_تعريب_ديريفيد_ين_يكسيبتيونس": "precis_i18n.derived.in_exceptions",
    "بريسيس_تعريب_ديريفيد_ين_يملك_كومبات": "precis_i18n.derived.in_has_compat",
    "بريسيس_تعريب_فاكتوري_جلب_بروفيل": "precis_i18n.factory.get_profile",
    "بريسيس_تعريب_كوديبوينتسيت_كوديبوينت_ضبط": "precis_i18n.codepointset.CodepointSet",
    "بريسيس_تعريب_كوديبوينتسيت_كوديبوينت_ضبط_عناصر": "precis_i18n.codepointset.CodepointSet.items",
    "بريسيس_تعريب_كوديك_سيرتش": "precis_i18n.codec.search",
    "بريسيس_تعريب_كونتيكست_رول_ارابيك_ينديك": "precis_i18n.context.rule_arabic_indic",
    "بريسيس_تعريب_كونتيكست_رول_جريك_كيريا": "precis_i18n.context.rule_greek_keraia",
    "بريسيس_تعريب_كونتيكست_رول_زيرو_ويدث_جوينير": "precis_i18n.context.rule_zero_width_joiner",
    "بريسيس_تعريب_كونتيكست_رول_زيرو_ويدث_نونجوينير": "precis_i18n.context.rule_zero_width_nonjoiner",
    "بريسيس_تعريب_كونتيكست_رول_كاتاكانا_ميدل_دوت": "precis_i18n.context.rule_katakana_middle_dot",
    "بريسيس_تعريب_كونتيكست_رول_ميدل_دوت": "precis_i18n.context.rule_middle_dot",
    "بريسيس_تعريب_كونتيكست_رول_هيبريو_بونكتواتيون": "precis_i18n.context.rule_hebrew_punctuation",
    "بريسيس_تعريب_كونتيكست_رول_يكستينديد_ارابيك_ينديك": "precis_i18n.context.rule_extended_arabic_indic",
    "بريسيس_تعريب_كونتيكست_كونتيكست_رول_خطأ": "precis_i18n.context.context_rule_error",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات": "precis_i18n.unicode.UnicodeData",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_ارابيك_ينديك": "precis_i18n.unicode.UnicodeData.arabic_indic",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_افتراضي_يجنورابل": "precis_i18n.unicode.UnicodeData.default_ignorable",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_بيديريكتيونال": "precis_i18n.unicode.UnicodeData.bidirectional",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_جريك_سكريبت": "precis_i18n.unicode.UnicodeData.greek_script",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_طبّق_نوناسي_سباك_إلى_اسي": "precis_i18n.unicode.UnicodeData.map_nonascii_space_to_ascii",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_فاليد_جوينتيب": "precis_i18n.unicode.UnicodeData.valid_jointype",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_كاتيجوري": "precis_i18n.unicode.UnicodeData.category",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_كومبينينج": "precis_i18n.unicode.UnicodeData.combining",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_كومبينينج_فيراما": "precis_i18n.unicode.UnicodeData.combining_virama",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_كونترول": "precis_i18n.unicode.UnicodeData.control",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_نورماليز": "precis_i18n.unicode.UnicodeData.normalize",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_نونتشاراكتير": "precis_i18n.unicode.UnicodeData.noncharacter",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_هيبريو_سكريبت": "precis_i18n.unicode.UnicodeData.hebrew_script",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_هيراجانا_كاتاكانا_هان_سكريبت": "precis_i18n.unicode.UnicodeData.hiragana_katakana_han_script",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_ولد_هانجول_جامو": "precis_i18n.unicode.UnicodeData.old_hangul_jamo",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_ويدث_طبّق": "precis_i18n.unicode.UnicodeData.width_map",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_يكستينديد_ارابيك_ينديك": "precis_i18n.unicode.UnicodeData.extended_arabic_indic",
    "بريسيس_تعريب_ونيكود_ونيكود_بيانات_يملك_كومبات": "precis_i18n.unicode.UnicodeData.has_compat",
}

PRECIS_I18N_CONSTS = {
    "بريسيس_تعريب_باسيكلاس_FREE_PVAL": "precis_i18n.baseclass.FREE_PVAL",
    "بريسيس_تعريب_باسيكلاس_بفاليد": "precis_i18n.baseclass.PVALID",
    "بريسيس_تعريب_باسيكلاس_كونتيكستج": "precis_i18n.baseclass.CONTEXTJ",
    "بريسيس_تعريب_باسيكلاس_كونتيكستو": "precis_i18n.baseclass.CONTEXTO",
    "بريسيس_تعريب_ديريفيد_FREE_PVAL": "precis_i18n.derived.FREE_PVAL",
    "بريسيس_تعريب_ديريفيد_بفاليد": "precis_i18n.derived.PVALID",
    "بريسيس_تعريب_ديريفيد_ديسالويد": "precis_i18n.derived.DISALLOWED",
    "بريسيس_تعريب_ديريفيد_كونتيكستج": "precis_i18n.derived.CONTEXTJ",
    "بريسيس_تعريب_ديريفيد_كونتيكستو": "precis_i18n.derived.CONTEXTO",
    "بريسيس_تعريب_ديريفيد_وناسيجنيد": "precis_i18n.derived.UNASSIGNED",
}

IMPORT_MODULES = ['precis_i18n', 'precis_i18n.baseclass', 'precis_i18n.bidi', 'precis_i18n.codec', 'precis_i18n.codepointset', 'precis_i18n.context', 'precis_i18n.derived', 'precis_i18n.factory', 'precis_i18n.profile', 'precis_i18n.unicode']
IMPORT_CHECK = r"(?<![\w.])(?:precis_i18n)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PRECIS_I18N_HELP = [
    "# precis_i18n - مكتبة precis_i18n للغة APL",
]

_PRECIS_I18N_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _precis_i18n_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PRECIS_I18N_CONSTS:
        return PRECIS_I18N_CONSTS[word]
    if word in PRECIS_I18N_FUNCS:
        return PRECIS_I18N_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PRECIS_I18N_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PRECIS_I18N_TOKEN.sub(_precis_i18n_replace, text)
