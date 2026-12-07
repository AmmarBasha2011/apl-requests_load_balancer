"""مولّد تلقائياً — مكتبة requests_load_balancer لـ APL.

مكتبة requests_load_balancer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية requests_load_balancer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REQUESTS_LOAD_BALANCER_FUNCS = {
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير": "requests_load_balancer.load_balancer.LoadBalancer",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_احذف": "requests_load_balancer.load_balancer.LoadBalancer.delete",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_باتش": "requests_load_balancer.load_balancer.LoadBalancer.patch",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_بوت": "requests_load_balancer.load_balancer.LoadBalancer.put",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_بوست": "requests_load_balancer.load_balancer.LoadBalancer.post",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_جلب": "requests_load_balancer.load_balancer.LoadBalancer.get",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_جلب_هيلثي_هوستس": "requests_load_balancer.load_balancer.LoadBalancer.get_healthy_hosts",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_جلب_ونهيلثي_هوستس": "requests_load_balancer.load_balancer.LoadBalancer.get_unhealthy_hosts",
    "ريكويستس_حمّل_بالانسير_حمّل_بالانسير_حمّل_بالانسير_ريسيت_هيلث": "requests_load_balancer.load_balancer.LoadBalancer.reset_health",
}

REQUESTS_LOAD_BALANCER_CONSTS = {
}

IMPORT_MODULES = ['requests_load_balancer', 'requests_load_balancer.load_balancer']
IMPORT_CHECK = r"(?<![\w.])(?:requests_load_balancer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REQUESTS_LOAD_BALANCER_HELP = [
    "# requests_load_balancer - مكتبة requests_load_balancer للغة APL",
]

_REQUESTS_LOAD_BALANCER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _requests_load_balancer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REQUESTS_LOAD_BALANCER_CONSTS:
        return REQUESTS_LOAD_BALANCER_CONSTS[word]
    if word in REQUESTS_LOAD_BALANCER_FUNCS:
        return REQUESTS_LOAD_BALANCER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REQUESTS_LOAD_BALANCER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REQUESTS_LOAD_BALANCER_TOKEN.sub(_requests_load_balancer_replace, text)
