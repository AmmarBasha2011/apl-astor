"""مولّد تلقائياً — مكتبة astor لـ APL.

مكتبة astor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية astor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASTOR_FUNCS = {
    "استور_تري_والك_تري_والك": "astor.tree_walk.TreeWalk",
    "استور_تري_والك_تري_والك_ريبلاك": "astor.tree_walk.TreeWalk.replace",
    "استور_تري_والك_تري_والك_سيتوب": "astor.tree_walk.TreeWalk.setup",
    "استور_تري_والك_تري_والك_والك": "astor.tree_walk.TreeWalk.walk",
    "استور_تري_والك_ميتا_سطّح": "astor.tree_walk.MetaFlatten",
    "استور_رتريب_اوت_بريب": "astor.rtrip.out_prep",
    "استور_رتريب_كونفيرت": "astor.rtrip.convert",
    "استور_رتريب_وساج": "astor.rtrip.usage",
    "استور_ساورك_ريبر_أضف_بارينس": "astor.source_repr.add_parens",
    "استور_ساورك_ريبر_بريتي_ساورك": "astor.source_repr.pretty_source",
    "استور_ساورك_ريبر_جلب_اسيجن_جراوبس": "astor.source_repr.get_assign_groups",
    "استور_ساورك_ريبر_ديليميتير_جراوبس": "astor.source_repr.delimiter_groups",
    "استور_ساورك_ريبر_عدد": "astor.source_repr.count",
    "استور_ساورك_ريبر_قسّم_أسطر": "astor.source_repr.split_lines",
    "استور_ساورك_ريبر_قسّم_جمّع": "astor.source_repr.split_group",
    "استور_ساورك_ريبر_وراب_سطر": "astor.source_repr.wrap_line",
    "استور_كود_جين_إلى_ساورك": "astor.code_gen.to_source",
    "استور_كود_جين_بريسيدينك_سيتير": "astor.code_gen.precedence_setter",
    "استور_كود_جين_ديليميت": "astor.code_gen.Delimit",
    "استور_كود_جين_ساورك_جينيراتور": "astor.code_gen.SourceGenerator",
    "استور_كود_جين_ساورك_جينيراتور_بودي": "astor.code_gen.SourceGenerator.body",
    "استور_كود_جين_ساورك_جينيراتور_بودي_ور_يلس": "astor.code_gen.SourceGenerator.body_or_else",
    "استور_كود_جين_ساورك_جينيراتور_ديكوراتورس": "astor.code_gen.SourceGenerator.decorators",
    "استور_كود_جين_ساورك_جينيراتور_ديليميت": "astor.code_gen.SourceGenerator.delimit",
    "استور_كود_جين_ساورك_جينيراتور_ستاتيمينت": "astor.code_gen.SourceGenerator.statement",
    "استور_كود_جين_ساورك_جينيراتور_فاصلة_قائمة": "astor.code_gen.SourceGenerator.comma_list",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اتريبوت": "astor.code_gen.SourceGenerator.visit_Attribute",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_احذف": "astor.code_gen.SourceGenerator.visit_Delete",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ارج": "astor.code_gen.SourceGenerator.visit_arg",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ارجومينتس": "astor.code_gen.SourceGenerator.visit_arguments",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_استدعاء": "astor.code_gen.SourceGenerator.visit_Call",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسم": "astor.code_gen.SourceGenerator.visit_Name",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسم_كونستانت": "astor.code_gen.SourceGenerator.visit_NameConstant",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسيجن": "astor.code_gen.SourceGenerator.visit_Assign",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسيرت": "astor.code_gen.SourceGenerator.visit_Assert",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسينك_فور": "astor.code_gen.SourceGenerator.visit_AsyncFor",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسينك_فونكتيون_ديف": "astor.code_gen.SourceGenerator.visit_AsyncFunctionDef",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اسينك_ويث": "astor.code_gen.SourceGenerator.visit_AsyncWith",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_الياس": "astor.code_gen.SourceGenerator.visit_alias",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ان_اسيجن": "astor.code_gen.SourceGenerator.visit_AnnAssign",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اوج_اسيجن": "astor.code_gen.SourceGenerator.visit_AugAssign",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_اويت": "astor.code_gen.SourceGenerator.visit_Await",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_باس": "astor.code_gen.SourceGenerator.visit_Pass",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_بايتات": "astor.code_gen.SourceGenerator.visit_Bytes",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_بريك": "astor.code_gen.SourceGenerator.visit_Break",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_برينت": "astor.code_gen.SourceGenerator.visit_Print",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_بين_وب": "astor.code_gen.SourceGenerator.visit_BinOp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_تري": "astor.code_gen.SourceGenerator.visit_Try",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_تري_فينالي": "astor.code_gen.SourceGenerator.visit_TryFinally",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_تري_يكسيبت": "astor.code_gen.SourceGenerator.visit_TryExcept",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_جلوبال": "astor.code_gen.SourceGenerator.visit_Global",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_جوينيد_نص": "astor.code_gen.SourceGenerator.visit_JoinedStr",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_جينيراتور_يكسب": "astor.code_gen.SourceGenerator.visit_GeneratorExp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ريبر": "astor.code_gen.SourceGenerator.visit_Repr",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ريتورن": "astor.code_gen.SourceGenerator.visit_Return",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ريس": "astor.code_gen.SourceGenerator.visit_Raise",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ستاريد": "astor.code_gen.SourceGenerator.visit_Starred",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_سوبسكريبت": "astor.code_gen.SourceGenerator.visit_Subscript",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_شريحة": "astor.code_gen.SourceGenerator.visit_Slice",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_صف": "astor.code_gen.SourceGenerator.visit_Tuple",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ضبط": "astor.code_gen.SourceGenerator.visit_Set",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ضبط_كومب": "astor.code_gen.SourceGenerator.visit_SetComp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_فهرس": "astor.code_gen.SourceGenerator.visit_Index",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_فور": "astor.code_gen.SourceGenerator.visit_For",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_فونكتيون_ديف": "astor.code_gen.SourceGenerator.visit_FunctionDef",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_قائمة": "astor.code_gen.SourceGenerator.visit_List",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_قائمة_كومب": "astor.code_gen.SourceGenerator.visit_ListComp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_قاموس": "astor.code_gen.SourceGenerator.visit_Dict",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_قاموس_كومب": "astor.code_gen.SourceGenerator.visit_DictComp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_كلاس_ديف": "astor.code_gen.SourceGenerator.visit_ClassDef",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_كومبار": "astor.code_gen.SourceGenerator.visit_Compare",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_كومبريهينسيون": "astor.code_gen.SourceGenerator.visit_comprehension",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_كونتينوي": "astor.code_gen.SourceGenerator.visit_Continue",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_كونستانت": "astor.code_gen.SourceGenerator.visit_Constant",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_لامبدا": "astor.code_gen.SourceGenerator.visit_Lambda",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_منطقي_وب": "astor.code_gen.SourceGenerator.visit_BoolOp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_مودول": "astor.code_gen.SourceGenerator.visit_Module",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ناميد_يكسبر": "astor.code_gen.SourceGenerator.visit_NamedExpr",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_نص": "astor.code_gen.SourceGenerator.visit_Str",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_نوم": "astor.code_gen.SourceGenerator.visit_Num",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_نونلوكال": "astor.code_gen.SourceGenerator.visit_Nonlocal",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_وناري_وب": "astor.code_gen.SourceGenerator.visit_UnaryOp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_وهيل": "astor.code_gen.SourceGenerator.visit_While",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ويث": "astor.code_gen.SourceGenerator.visit_With",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ويثيتيم": "astor.code_gen.SourceGenerator.visit_withitem",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يف": "astor.code_gen.SourceGenerator.visit_If",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يف_يكسب": "astor.code_gen.SourceGenerator.visit_IfExp",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يكسبر": "astor.code_gen.SourceGenerator.visit_Expr",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يكسبريسيون": "astor.code_gen.SourceGenerator.visit_Expression",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يكست_شريحة": "astor.code_gen.SourceGenerator.visit_ExtSlice",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يكسيبت_هاندلير": "astor.code_gen.SourceGenerator.visit_ExceptHandler",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يكسيك": "astor.code_gen.SourceGenerator.visit_Exec",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يلد": "astor.code_gen.SourceGenerator.visit_Yield",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يلد_فروم": "astor.code_gen.SourceGenerator.visit_YieldFrom",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يليبسيس": "astor.code_gen.SourceGenerator.visit_Ellipsis",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يمبورت": "astor.code_gen.SourceGenerator.visit_Import",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_يمبورت_فروم": "astor.code_gen.SourceGenerator.visit_ImportFrom",
    "استور_كود_جين_ساورك_جينيراتور_فيسيت_ينتيراكتيف": "astor.code_gen.SourceGenerator.visit_Interactive",
    "استور_كود_جين_ساورك_جينيراتور_كونديتيونال_اكتب": "astor.code_gen.SourceGenerator.conditional_write",
    "استور_كود_جين_ساورك_جينيراتور_نيولين": "astor.code_gen.SourceGenerator.newline",
    "استور_كود_جين_ساورك_جينيراتور_يلس_بودي": "astor.code_gen.SourceGenerator.else_body",
    "استور_ملف_وتيل_كود_إلى_است": "astor.file_util.CodeToAst",
    "استور_ملف_وتيل_كود_إلى_است_بارس_ملف": "astor.file_util.CodeToAst.parse_file",
    "استور_ملف_وتيل_كود_إلى_است_جد_بي_فيليس": "astor.file_util.CodeToAst.find_py_files",
    "استور_ملف_وتيل_كود_إلى_است_جلب_ملف_معلومات": "astor.file_util.CodeToAst.get_file_info",
    "استور_نص_ريبر_بريتي_نص": "astor.string_repr.pretty_string",
    "استور_نص_ريبر_سبيسيال_ونيكود": "astor.string_repr.special_unicode",
    "استور_نص_ريبر_نص_تريبليكوت_ريبر": "astor.string_repr.string_triplequote_repr",
    "استور_نود_وتيل_الو_است_كومباريسون": "astor.node_util.allow_ast_comparison",
    "استور_نود_وتيل_تكرار_نود": "astor.node_util.iter_node",
    "استور_نود_وتيل_ستريب_تري": "astor.node_util.strip_tree",
    "استور_نود_وتيل_فاست_كومبار": "astor.node_util.fast_compare",
    "استور_نود_وتيل_فرّغ_تري": "astor.node_util.dump_tree",
    "استور_نود_وتيل_نون_يكسيستينت": "astor.node_util.NonExistent",
    "استور_نود_وتيل_يكسبليسيت_نود_فيسيتور": "astor.node_util.ExplicitNodeVisitor",
    "استور_نود_وتيل_يكسبليسيت_نود_فيسيتور_ابورت_فيسيت": "astor.node_util.ExplicitNodeVisitor.abort_visit",
    "استور_نود_وتيل_يكسبليسيت_نود_فيسيتور_فيسيت": "astor.node_util.ExplicitNodeVisitor.visit",
    "استور_وب_وتيل_بريسيدينك": "astor.op_util.Precedence",
    "استور_وب_وتيل_جلب_وب_بريسيدينك": "astor.op_util.get_op_precedence",
    "استور_وب_وتيل_جلب_وب_سيمبول": "astor.op_util.get_op_symbol",
}

ASTOR_CONSTS = {
    "استور_ROOT": "astor.ROOT",
}

IMPORT_MODULES = ['astor', 'astor.code_gen', 'astor.file_util', 'astor.node_util', 'astor.op_util', 'astor.rtrip', 'astor.source_repr', 'astor.string_repr', 'astor.tree_walk']
IMPORT_CHECK = r"(?<![\w.])(?:astor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASTOR_HELP = [
    "# astor - مكتبة astor للغة APL",
]

_ASTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _astor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASTOR_CONSTS:
        return ASTOR_CONSTS[word]
    if word in ASTOR_FUNCS:
        return ASTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASTOR_TOKEN.sub(_astor_replace, text)
