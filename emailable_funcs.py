"""مولّد تلقائياً — مكتبة emailable لـ APL.

مكتبة emailable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية emailable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EMAILABLE_FUNCS = {
    "يميلابل_خطأ_اوث_خطأ": "emailable.error.AuthError",
    "يميلابل_خطأ_بيمينت_ريكويريد_خطأ": "emailable.error.PaymentRequiredError",
    "يميلابل_خطأ_ريساورك_نوت_فاوند_خطأ": "emailable.error.ResourceNotFoundError",
    "يميلابل_خطأ_سيرفير_ونافيلابل_خطأ": "emailable.error.ServerUnavailableError",
    "يميلابل_خطأ_كلينت_خطأ": "emailable.error.ClientError",
    "يميلابل_خطأ_معدل_حد_يكسيديد_خطأ": "emailable.error.RateLimitExceededError",
    "يميلابل_ريسبونس_ريسبونس": "emailable.response.Response",
    "يميلابل_كلينت_كلينت": "emailable.client.Client",
    "يميلابل_كلينت_كلينت_اكاونت": "emailable.client.Client.account",
    "يميلابل_كلينت_كلينت_باتش": "emailable.client.Client.batch",
    "يميلابل_كلينت_كلينت_باتش_ستاتوس": "emailable.client.Client.batch_status",
    "يميلابل_كلينت_كلينت_فيريفي": "emailable.client.Client.verify",
}

EMAILABLE_CONSTS = {
}

IMPORT_MODULES = ['emailable', 'emailable.client', 'emailable.error', 'emailable.response']
IMPORT_CHECK = r"(?<![\w.])(?:emailable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EMAILABLE_HELP = [
    "# emailable - مكتبة emailable للغة APL",
]

_EMAILABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _emailable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EMAILABLE_CONSTS:
        return EMAILABLE_CONSTS[word]
    if word in EMAILABLE_FUNCS:
        return EMAILABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EMAILABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EMAILABLE_TOKEN.sub(_emailable_replace, text)
