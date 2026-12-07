"""مولّد تلقائياً — مكتبة pytest_subtests لـ APL.

مكتبة pytest_subtests للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_subtests، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_SUBTESTS_FUNCS = {
    "بيتيست_سوبتيستس_بلوجين_بيتيست_ادوبتيون": "pytest_subtests.plugin.pytest_addoption",
    "بيتيست_سوبتيستس_بلوجين_بيتيست_ريبورت_إلى_سيرياليزابل": "pytest_subtests.plugin.pytest_report_to_serializable",
    "بيتيست_سوبتيستس_بلوجين_بيتيست_ريبورت_تيستستاتوس": "pytest_subtests.plugin.pytest_report_teststatus",
    "بيتيست_سوبتيستس_بلوجين_بيتيست_ريبورت_فروم_سيرياليزابل": "pytest_subtests.plugin.pytest_report_from_serializable",
    "بيتيست_سوبتيستس_بلوجين_بيتيست_كونفيجور": "pytest_subtests.plugin.pytest_configure",
    "بيتيست_سوبتيستس_بلوجين_بيتيست_ونكونفيجور": "pytest_subtests.plugin.pytest_unconfigure",
    "بيتيست_سوبتيستس_بلوجين_سوب_تيست_ريبورت": "pytest_subtests.plugin.SubTestReport",
    "بيتيست_سوبتيستس_بلوجين_سوب_تيست_ريبورت_سوب_تيست_ديسكريبتيون": "pytest_subtests.plugin.SubTestReport.sub_test_description",
    "بيتيست_سوبتيستس_بلوجين_سوب_تيست_كونتيكست": "pytest_subtests.plugin.SubTestContext",
    "بيتيست_سوبتيستس_بلوجين_سوب_تيستس": "pytest_subtests.plugin.SubTests",
    "بيتيست_سوبتيستس_بلوجين_سوب_تيستس_تيست": "pytest_subtests.plugin.SubTests.test",
    "بيتيست_سوبتيستس_بلوجين_كابتوريد": "pytest_subtests.plugin.Captured",
    "بيتيست_سوبتيستس_بلوجين_كابتوريد_حدّث_ريبورت": "pytest_subtests.plugin.Captured.update_report",
    "بيتيست_سوبتيستس_بلوجين_كابتوريد_لوجس": "pytest_subtests.plugin.CapturedLogs",
    "بيتيست_سوبتيستس_بلوجين_كابتوريد_لوجس_حدّث_ريبورت": "pytest_subtests.plugin.CapturedLogs.update_report",
    "بيتيست_سوبتيستس_بلوجين_كابتورينج_اوتبوت": "pytest_subtests.plugin.capturing_output",
    "بيتيست_سوبتيستس_بلوجين_كابتورينج_لوجس": "pytest_subtests.plugin.capturing_logs",
    "بيتيست_سوبتيستس_بلوجين_ماك_استدعاء_معلومات": "pytest_subtests.plugin.make_call_info",
    "بيتيست_سوبتيستس_بلوجين_نول_كابتوريد_لوجس": "pytest_subtests.plugin.NullCapturedLogs",
    "بيتيست_سوبتيستس_بلوجين_نول_كابتوريد_لوجس_حدّث_ريبورت": "pytest_subtests.plugin.NullCapturedLogs.update_report",
    "بيتيست_سوبتيستس_بلوجين_يجنور_بيتيست_بريفات_وارنينج": "pytest_subtests.plugin.ignore_pytest_private_warning",
}

PYTEST_SUBTESTS_CONSTS = {
    "بيتيست_سوبتيستس_بلوجين_TYPE_تشيكينج": "pytest_subtests.plugin.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_subtests', 'pytest_subtests.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_subtests)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_SUBTESTS_HELP = [
    "# pytest_subtests - مكتبة pytest_subtests للغة APL",
]

_PYTEST_SUBTESTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_subtests_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_SUBTESTS_CONSTS:
        return PYTEST_SUBTESTS_CONSTS[word]
    if word in PYTEST_SUBTESTS_FUNCS:
        return PYTEST_SUBTESTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_SUBTESTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_SUBTESTS_TOKEN.sub(_pytest_subtests_replace, text)
