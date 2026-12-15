"""مولّد تلقائياً — مكتبة flask_menu لـ APL.

مكتبة flask_menu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_menu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_MENU_FUNCS = {
    "فلاسك_مينو_مينو_شرط_FALSE": "flask_menu.menu.CONDITION_FALSE",
    "فلاسك_مينو_مينو_شرط_TRUE": "flask_menu.menu.CONDITION_TRUE",
    "فلاسك_مينو_مينو_مينو_نود": "flask_menu.menu.MenuNode",
    "فلاسك_مينو_مينو_مينو_نود_ريجيستير": "flask_menu.menu.MenuNode.register",
    "فلاسك_مينو_مينو_مينو_نود_سوبمينو": "flask_menu.menu.MenuNode.submenu",
    "فلاسك_مينو_مينو_مينو_نود_قائمة_مسار": "flask_menu.menu.MenuNode.list_path",
    "فلاسك_مينو_مينو_مينو_نود_هيد": "flask_menu.menu.MenuNode.hide",
    "فلاسك_مينو_مينو_مينو_نود_يملك_اكتيف_تشيلد": "flask_menu.menu.MenuNode.has_active_child",
    "فلاسك_مينو_مينو_مينو_نود_يملك_فيسيبل_تشيلد": "flask_menu.menu.MenuNode.has_visible_child",
    "فلاسك_مينو_يكست_مينو": "flask_menu.ext.Menu",
    "فلاسك_مينو_يكست_مينو_روت": "flask_menu.ext.Menu.root",
    "فلاسك_مينو_يكست_مينو_ينيت_اب": "flask_menu.ext.Menu.init_app",
}

FLASK_MENU_CONSTS = {
}

IMPORT_MODULES = ['flask_menu', 'flask_menu.ext', 'flask_menu.menu']
IMPORT_CHECK = r"(?<![\w.])(?:flask_menu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_MENU_HELP = [
    "# flask_menu - مكتبة flask_menu للغة APL",
]

_FLASK_MENU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_menu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_MENU_CONSTS:
        return FLASK_MENU_CONSTS[word]
    if word in FLASK_MENU_FUNCS:
        return FLASK_MENU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_MENU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_MENU_TOKEN.sub(_flask_menu_replace, text)
