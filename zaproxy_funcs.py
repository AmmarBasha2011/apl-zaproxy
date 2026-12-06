"""مولّد تلقائياً — مكتبة zaproxy لـ APL.

مكتبة zapv2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية zapv2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ZAPROXY_FUNCS = {
    "زابف_2_ZA_بف_2": "zapv2.ZAPv2",
    "زابف_2_ZA_بف_2_ورلوبين": "zapv2.ZAPv2.urlopen",
    "زابف_2_إحصاءات_إحصاءات": "zapv2.stats.stats",
    "زابف_2_اليرت_اليرت": "zapv2.alert.alert",
    "زابف_2_بارامس_بارامس": "zapv2.params.params",
    "زابف_2_برك_برك": "zapv2.brk.brk",
    "زابف_2_بنه_بنه": "zapv2.pnh.pnh",
    "زابف_2_ريتيست_ريتيست": "zapv2.retest.retest",
    "زابف_2_ريفيل_ريفيل": "zapv2.reveal.reveal",
    "زابف_2_كونتيكست_كونتيكست": "zapv2.context.context",
}

ZAPROXY_CONSTS = {
}

IMPORT_MODULES = ['zapv2', 'zapv2.accessControl', 'zapv2.acsrf', 'zapv2.ajaxSpider', 'zapv2.alert', 'zapv2.alertFilter', 'zapv2.ascan', 'zapv2.authentication', 'zapv2.authorization', 'zapv2.automation', 'zapv2.autoupdate', 'zapv2.brk', 'zapv2.client', 'zapv2.clientSpider', 'zapv2.context', 'zapv2.core', 'zapv2.custompayloads', 'zapv2.exim', 'zapv2.forcedUser', 'zapv2.graphql', 'zapv2.httpSessions', 'zapv2.localProxies', 'zapv2.network', 'zapv2.oast', 'zapv2.openapi', 'zapv2.params', 'zapv2.pnh', 'zapv2.postman', 'zapv2.pscan', 'zapv2.replacer', 'zapv2.reports', 'zapv2.retest', 'zapv2.reveal', 'zapv2.revisit', 'zapv2.ruleConfig', 'zapv2.script', 'zapv2.search', 'zapv2.selenium', 'zapv2.sessionManagement', 'zapv2.soap', 'zapv2.spider', 'zapv2.stats', 'zapv2.users', 'zapv2.wappalyzer', 'zapv2.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:zapv2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ZAPROXY_HELP = [
    "# zaproxy - مكتبة zapv2 للغة APL",
]

_ZAPROXY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _zaproxy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ZAPROXY_CONSTS:
        return ZAPROXY_CONSTS[word]
    if word in ZAPROXY_FUNCS:
        return ZAPROXY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ZAPROXY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ZAPROXY_TOKEN.sub(_zaproxy_replace, text)
