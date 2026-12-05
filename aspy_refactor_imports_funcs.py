"""مولّد تلقائياً — مكتبة aspy_refactor_imports لـ APL.

مكتبة aspy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aspy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASPY_REFACTOR_IMPORTS_FUNCS = {
    "اسبي_ريفاكتور_يمبورتس_رتّب_رتّب": "aspy.refactor_imports.sort.sort",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_كلاسيفي_يمبورت": "aspy.refactor_imports.classify.classify_import",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع": "aspy.refactor_imports.classify.ImportType",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_صف_لوير": "aspy.refactor_imports.import_obj.tuple_lower",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت": "aspy.refactor_imports.import_obj.FromImport",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_إلى_نص": "aspy.refactor_imports.import_obj.FromImport.to_text",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح": "aspy.refactor_imports.import_obj.FromImport.sort_key",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح_2": "aspy.refactor_imports.import_obj.FromImportSortKey",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_رتّب_مفتاح_فروم_بيثون_است": "aspy.refactor_imports.import_obj.FromImportSortKey.from_python_ast",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_فروم_نص": "aspy.refactor_imports.import_obj.FromImport.from_str",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_فروم_يمبورت_قسّم_يمبورتس": "aspy.refactor_imports.import_obj.FromImport.split_imports",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_وبج_فروم_نص": "aspy.refactor_imports.import_obj.import_obj_from_str",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت": "aspy.refactor_imports.import_obj.ImportImport",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_إلى_نص": "aspy.refactor_imports.import_obj.ImportImport.to_text",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح": "aspy.refactor_imports.import_obj.ImportImport.sort_key",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح_2": "aspy.refactor_imports.import_obj.ImportImportSortKey",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_رتّب_مفتاح_فروم_بيثون_است": "aspy.refactor_imports.import_obj.ImportImportSortKey.from_python_ast",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_فروم_نص": "aspy.refactor_imports.import_obj.ImportImport.from_str",
    "اسبي_ريفاكتور_يمبورتس_يمبورت_وبج_يمبورت_يمبورت_قسّم_يمبورتس": "aspy.refactor_imports.import_obj.ImportImport.split_imports",
}

ASPY_REFACTOR_IMPORTS_CONSTS = {
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_باكاجيس_PATH": "aspy.refactor_imports.classify.PACKAGES_PATH",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_THIRD_PARTY": "aspy.refactor_imports.classify.ImportType.THIRD_PARTY",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_ابليكاتيون": "aspy.refactor_imports.classify.ImportType.APPLICATION",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_بويلتين": "aspy.refactor_imports.classify.ImportType.BUILTIN",
    "اسبي_ريفاكتور_يمبورتس_كلاسيفي_يمبورت_نوع_فوتور": "aspy.refactor_imports.classify.ImportType.FUTURE",
}

IMPORT_MODULES = ['aspy', 'aspy.refactor_imports.classify', 'aspy.refactor_imports.import_obj', 'aspy.refactor_imports.sort']
IMPORT_CHECK = r"(?<![\w.])(?:aspy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASPY_REFACTOR_IMPORTS_HELP = [
    "# aspy_refactor_imports - مكتبة aspy للغة APL",
]

_ASPY_REFACTOR_IMPORTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aspy_refactor_imports_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASPY_REFACTOR_IMPORTS_CONSTS:
        return ASPY_REFACTOR_IMPORTS_CONSTS[word]
    if word in ASPY_REFACTOR_IMPORTS_FUNCS:
        return ASPY_REFACTOR_IMPORTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASPY_REFACTOR_IMPORTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASPY_REFACTOR_IMPORTS_TOKEN.sub(_aspy_refactor_imports_replace, text)
