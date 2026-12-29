Last updated: 2026-12-06

# مكتبة pyisemail للغة APL

مكتبة pyisemail للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyisemail`.

## التثبيت

```
عمار مكتبة تحميل pyisemail
```

أو من داخل مشروعك:

```apl
استورد pyisemail
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyisemail`، فلازم تكون متسطبة:

```
pip install pyIsEmail
```

## الكلمات اللي بتضيفها

**34 عنصراً عربياً** (الدوال: 23، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس` | `pyisemail.diagnosis.base_diagnosis.BaseDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس_جلب_ريفيرينسيس` | `pyisemail.diagnosis.base_diagnosis.BaseDiagnosis.get_references` | دالة |
| `بيسيميل_دياجنوسيس_جتلد_دياجنوسيس_GTLD_دياجنوسيس` | `pyisemail.diagnosis.gtld_diagnosis.GTLDDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_دنس_دياجنوسيس_DNS_دياجنوسيس` | `pyisemail.diagnosis.dns_diagnosis.DNSDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديبريكاتيد_دياجنوسيس` | `pyisemail.diagnosis.deprecated_diagnosis.DeprecatedDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_رفك_5321_دياجنوسيس_RFC_5321_دياجنوسيس` | `pyisemail.diagnosis.rfc5321_diagnosis.RFC5321Diagnosis` | دالة |
| `بيسيميل_دياجنوسيس_رفك_5322_دياجنوسيس_RFC_5322_دياجنوسيس` | `pyisemail.diagnosis.rfc5322_diagnosis.RFC5322Diagnosis` | دالة |
| `بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس` | `pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_كفوس_دياجنوسيس_CFWS_دياجنوسيس` | `pyisemail.diagnosis.cfws_diagnosis.CFWSDiagnosis` | دالة |
| `بيسيميل_دياجنوسيس_ينفاليد_دياجنوسيس_ينفاليد_دياجنوسيس` | `pyisemail.diagnosis.invalid_diagnosis.InvalidDiagnosis` | دالة |
| `بيسيميل_ريفيرينك_ريفيرينك` | `pyisemail.reference.Reference` | دالة |
| `بيسيميل_فاليداتورس_بارسير_فاليداتور_إلى_حرف` | `pyisemail.validators.parser_validator.to_char` | دالة |
| `بيسيميل_فاليداتورس_بارسير_فاليداتور_بارسير_فاليداتور` | `pyisemail.validators.parser_validator.ParserValidator` | دالة |
| `بيسيميل_فاليداتورس_بارسير_فاليداتور_بارسير_فاليداتور_هل_يميل` | `pyisemail.validators.parser_validator.ParserValidator.is_email` | دالة |
| `بيسيميل_فاليداتورس_جتلد_فاليداتور_GTLD_فاليداتور` | `pyisemail.validators.gtld_validator.GTLDValidator` | دالة |
| `بيسيميل_فاليداتورس_جتلد_فاليداتور_GTLD_فاليداتور_هل_فاليد` | `pyisemail.validators.gtld_validator.GTLDValidator.is_valid` | دالة |
| `بيسيميل_فاليداتورس_دنس_فاليداتور_DNS_فاليداتور` | `pyisemail.validators.dns_validator.DNSValidator` | دالة |
| `بيسيميل_فاليداتورس_دنس_فاليداتور_DNS_فاليداتور_هل_فاليد` | `pyisemail.validators.dns_validator.DNSValidator.is_valid` | دالة |
| `بيسيميل_هل_يميل` | `pyisemail.is_email` | دالة |
| `بيسيميل_وتيلس_ينوم` | `pyisemail.utils.enum` | دالة |
| `بيسيميل_يميل_فاليداتور_يميل_فاليداتور` | `pyisemail.email_validator.EmailValidator` | دالة |
| `بيسيميل_يميل_فاليداتور_يميل_فاليداتور_هل_فاليد` | `pyisemail.email_validator.EmailValidator.is_valid` | دالة |
| `بيسيميل_يميل_فاليداتور_يميل_فاليداتور_هل_يميل` | `pyisemail.email_validator.EmailValidator.is_email` | دالة |
| `بيسيميل_دياجنوسيس_أساس_دياجنوسيس_أساس_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.base_diagnosis.BaseDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_جتلد_دياجنوسيس_GTLD_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.gtld_diagnosis.GTLDDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_دنس_دياجنوسيس_DNS_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.dns_diagnosis.DNSDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديبريكاتيد_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.deprecated_diagnosis.DeprecatedDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_رفك_5321_دياجنوسيس_RFC_5321_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.rfc5321_diagnosis.RFC5321Diagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_رفك_5322_دياجنوسيس_RFC_5322_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.rfc5322_diagnosis.RFC5322Diagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_فاليد_دياجنوسيس_فاليد_دياجنوسيس_ميساج` | `pyisemail.diagnosis.valid_diagnosis.ValidDiagnosis.MESSAGE` | ثابت |
| `بيسيميل_دياجنوسيس_كفوس_دياجنوسيس_CFWS_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.cfws_diagnosis.CFWSDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_دياجنوسيس_ينفاليد_دياجنوسيس_ينفاليد_دياجنوسيس_ديسكريبتيون` | `pyisemail.diagnosis.invalid_diagnosis.InvalidDiagnosis.DESCRIPTION` | ثابت |
| `بيسيميل_فاليداتورس_دنس_فاليداتور_MX` | `pyisemail.validators.dns_validator.MX` | ثابت |
