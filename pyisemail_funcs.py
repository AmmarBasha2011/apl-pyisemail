"""مولّد تلقائياً — مكتبة pyisemail لـ APL.

مكتبة pyisemail للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyisemail، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYISEMAIL_FUNCS = {
    "بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس": "pyisemail.diagnosis.base_diagnosis.BaseDiagnosis",
    "بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس_جلب_ريفيرينسيس": "pyisemail.diagnosis.base_diagnosis.BaseDiagnosis.get_references",
    "بيسيميل_دياجنوسيس_جتلد_دياجنوسيس_GTLD_دياجنوسيس": "pyisemail.diagnosis.gtld_diagnosis.GTLDDiagnosis",
    "بيسيميل_دياجنوسيس_دنس_دياجنوسيس_DNS_دياجنوسيس": "pyisemail.diagnosis.dns_diagnosis.DNSDiagnosis",
    "بيسيميل_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديبريكاتيد_دياجنوسيس": "pyisemail.diagnosis.deprecated_diagnosis.DeprecatedDiagnosis",
    "بيسيميل_دياجنوسيس_رفك_5321_دياجنوسيس_RFC_5321_دياجنوسيس": "pyisemail.diagnosis.rfc5321_diagnosis.RFC5321Diagnosis",
    "بيسيميل_دياجنوسيس_رفك_5322_دياجنوسيس_RFC_5322_دياجنوسيس": "pyisemail.diagnosis.rfc5322_diagnosis.RFC5322Diagnosis",
    "بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس": "pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis",
    "بيسيميل_دياجنوسيس_كفوس_دياجنوسيس_CFWS_دياجنوسيس": "pyisemail.diagnosis.cfws_diagnosis.CFWSDiagnosis",
    "بيسيميل_دياجنوسيس_ينفاليد_دياجنوسيس_ينفاليد_دياجنوسيس": "pyisemail.diagnosis.invalid_diagnosis.InvalidDiagnosis",
    "بيسيميل_ريفيرينك_ريفيرينك": "pyisemail.reference.Reference",
    "بيسيميل_فاليداتورس_بارسير_فاليداتور_إلى_حرف": "pyisemail.validators.parser_validator.to_char",
    "بيسيميل_فاليداتورس_بارسير_فاليداتور_بارسير_فاليداتور": "pyisemail.validators.parser_validator.ParserValidator",
    "بيسيميل_فاليداتورس_بارسير_فاليداتور_بارسير_فاليداتور_هل_يميل": "pyisemail.validators.parser_validator.ParserValidator.is_email",
    "بيسيميل_فاليداتورس_جتلد_فاليداتور_GTLD_فاليداتور": "pyisemail.validators.gtld_validator.GTLDValidator",
    "بيسيميل_فاليداتورس_جتلد_فاليداتور_GTLD_فاليداتور_هل_فاليد": "pyisemail.validators.gtld_validator.GTLDValidator.is_valid",
    "بيسيميل_فاليداتورس_دنس_فاليداتور_DNS_فاليداتور": "pyisemail.validators.dns_validator.DNSValidator",
    "بيسيميل_فاليداتورس_دنس_فاليداتور_DNS_فاليداتور_هل_فاليد": "pyisemail.validators.dns_validator.DNSValidator.is_valid",
    "بيسيميل_هل_يميل": "pyisemail.is_email",
    "بيسيميل_وتيلس_ينوم": "pyisemail.utils.enum",
    "بيسيميل_يميل_فاليداتور_يميل_فاليداتور": "pyisemail.email_validator.EmailValidator",
    "بيسيميل_يميل_فاليداتور_يميل_فاليداتور_هل_فاليد": "pyisemail.email_validator.EmailValidator.is_valid",
    "بيسيميل_يميل_فاليداتور_يميل_فاليداتور_هل_يميل": "pyisemail.email_validator.EmailValidator.is_email",
}

PYISEMAIL_CONSTS = {
    "بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.base_diagnosis.BaseDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_جتلد_دياجنوسيس_GTLD_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.gtld_diagnosis.GTLDDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_دنس_دياجنوسيس_DNS_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.dns_diagnosis.DNSDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.deprecated_diagnosis.DeprecatedDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_رفك_5321_دياجنوسيس_RFC_5321_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.rfc5321_diagnosis.RFC5321Diagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_رفك_5322_دياجنوسيس_RFC_5322_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.rfc5322_diagnosis.RFC5322Diagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس_ميساج": "pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis.MESSAGE",
    "بيسيميل_دياجنوسيس_كفوس_دياجنوسيس_CFWS_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.cfws_diagnosis.CFWSDiagnosis.DESCRIPTION",
    "بيسيميل_دياجنوسيس_ينفاليد_دياجنوسيس_ينفاليد_دياجنوسيس_ديسكريبتيون": "pyisemail.diagnosis.invalid_diagnosis.InvalidDiagnosis.DESCRIPTION",
    "بيسيميل_فاليداتورس_دنس_فاليداتور_MX": "pyisemail.validators.dns_validator.MX",
}

IMPORT_MODULES = ['pyisemail', 'pyisemail.diagnosis.base_diagnosis', 'pyisemail.diagnosis.cfws_diagnosis', 'pyisemail.diagnosis.deprecated_diagnosis', 'pyisemail.diagnosis.dns_diagnosis', 'pyisemail.diagnosis.gtld_diagnosis', 'pyisemail.diagnosis.invalid_diagnosis', 'pyisemail.diagnosis.rfc5321_diagnosis', 'pyisemail.diagnosis.rfc5322_diagnosis', 'pyisemail.diagnosis.valid_diagnosis', 'pyisemail.email_validator', 'pyisemail.reference', 'pyisemail.utils', 'pyisemail.validators.dns_validator', 'pyisemail.validators.gtld_validator', 'pyisemail.validators.parser_validator']
IMPORT_CHECK = r"(?<![\w.])(?:pyisemail)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYISEMAIL_HELP = [
    "# pyisemail - مكتبة pyisemail للغة APL",
]

_PYISEMAIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyisemail_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYISEMAIL_CONSTS:
        return PYISEMAIL_CONSTS[word]
    if word in PYISEMAIL_FUNCS:
        return PYISEMAIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYISEMAIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYISEMAIL_TOKEN.sub(_pyisemail_replace, text)
