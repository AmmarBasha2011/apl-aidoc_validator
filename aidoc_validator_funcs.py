"""مولّد تلقائياً — مكتبة aidoc_validator لـ APL.

مكتبة aidoc_validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aidoc_validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIDOC_VALIDATOR_FUNCS = {
    "يدوك_فاليداتور_إعداد_إعداد": "aidoc_validator.config.Config",
    "يدوك_فاليداتور_فاليداتور_فاليداتور": "aidoc_validator.validator.Validator",
    "يدوك_فاليداتور_فاليداتور_فاليداتور_فاليدات_دوكومينت": "aidoc_validator.validator.Validator.validateDocument",
    "يدوك_فاليداتور_فاليداتور_فاليداتور_فاليدات_فاك": "aidoc_validator.validator.Validator.validateFace",
    "يدوك_فاليداتور_فاليداتور_فاليداتور_يكستراكت_نص": "aidoc_validator.validator.Validator.extractText",
    "يدوك_فاليداتور_يكسيبتيونس_AI_فاليداتور_خطأ": "aidoc_validator.exceptions.AIValidatorError",
    "يدوك_فاليداتور_يكسيبتيونس_API_خطأ": "aidoc_validator.exceptions.APIError",
    "يدوك_فاليداتور_يكسيبتيونس_اوثينتيكاتيون_خطأ": "aidoc_validator.exceptions.AuthenticationError",
    "يدوك_فاليداتور_يكسيبتيونس_فاليداتيون_خطأ": "aidoc_validator.exceptions.ValidationError",
}

AIDOC_VALIDATOR_CONSTS = {
    "يدوك_فاليداتور_إعداد_إعداد_BASE_URL": "aidoc_validator.config.Config.BASE_URL",
    "يدوك_فاليداتور_إعداد_إعداد_QUEUE_يندبوينت": "aidoc_validator.config.Config.QUEUE_ENDPOINT",
    "يدوك_فاليداتور_إعداد_إعداد_افتراضي_مهلة": "aidoc_validator.config.Config.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['aidoc_validator', 'aidoc_validator.config', 'aidoc_validator.exceptions', 'aidoc_validator.validator']
IMPORT_CHECK = r"(?<![\w.])(?:aidoc_validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIDOC_VALIDATOR_HELP = [
    "# aidoc_validator - مكتبة aidoc_validator للغة APL",
]

_AIDOC_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aidoc_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIDOC_VALIDATOR_CONSTS:
        return AIDOC_VALIDATOR_CONSTS[word]
    if word in AIDOC_VALIDATOR_FUNCS:
        return AIDOC_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIDOC_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIDOC_VALIDATOR_TOKEN.sub(_aidoc_validator_replace, text)
