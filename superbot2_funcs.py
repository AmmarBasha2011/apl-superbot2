"""مولّد تلقائياً — مكتبة superbot2 لـ APL.

مكتبة examples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية examples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPERBOT2_FUNCS = {
    "يكسامبليس_سيرفير_يكسامبل_VLA_بوليسي": "examples.server_example.VLAPolicy",
    "يكسامبليس_سيرفير_يكسامبل_VLA_بوليسي_فوروارد": "examples.server_example.VLAPolicy.forward",
    "يكسامبليس_سيرفير_يكسامبل_شغّل_ريموت_سيرفير": "examples.server_example.run_remote_server",
    "يكسامبليس_سيرفير_يكسامبل_شغّل_لوكال_سيرفير": "examples.server_example.run_local_server",
    "يكسامبليس_كلينت_يكسامبل_شغّل_ريموت_ريكويستس": "examples.client_example.run_remote_requests",
    "يكسامبليس_كلينت_يكسامبل_شغّل_لوكال_ريكويستس": "examples.client_example.run_local_requests",
}

SUPERBOT2_CONSTS = {
}

IMPORT_MODULES = ['examples', 'examples.client_example', 'examples.server_example']
IMPORT_CHECK = r"(?<![\w.])(?:examples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPERBOT2_HELP = [
    "# superbot2 - مكتبة examples للغة APL",
]

_SUPERBOT2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _superbot2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPERBOT2_CONSTS:
        return SUPERBOT2_CONSTS[word]
    if word in SUPERBOT2_FUNCS:
        return SUPERBOT2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPERBOT2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPERBOT2_TOKEN.sub(_superbot2_replace, text)
