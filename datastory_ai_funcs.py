"""مولّد تلقائياً — مكتبة datastory_ai لـ APL.

مكتبة datastory للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datastory، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATASTORY_AI_FUNCS = {
    "داتاستوري_بيانات_ستوري": "datastory.DataStory",
    "داتاستوري_بيانات_ستوري_اناليز": "datastory.DataStory.analyze",
    "داتاستوري_بيانات_ستوري_جينيرات_ناراتيف": "datastory.DataStory.generate_narrative",
    "داتاستوري_بيانات_ستوري_حمّل": "datastory.DataStory.load",
    "داتاستوري_بيانات_ستوري_يكسبورت": "datastory.DataStory.export",
    "داتاستوري_بيانات_ستوري_يكستراكت_ينسيغتس": "datastory.DataStory.extract_insights",
    "داتاستوري_فورماتيرس_ريبورت_فورماتير_ريبورت_فورماتير": "datastory.formatters.report_formatter.ReportFormatter",
    "داتاستوري_فورماتيرس_ريبورت_فورماتير_ريبورت_فورماتير_يكسبورت": "datastory.formatters.report_formatter.ReportFormatter.export",
    "داتاستوري_كور_اناليزير_بيانات_اناليزير": "datastory.core.analyzer.DataAnalyzer",
    "داتاستوري_كور_اناليزير_بيانات_اناليزير_اناليز": "datastory.core.analyzer.DataAnalyzer.analyze",
    "داتاستوري_كور_ينسيغتس_ينسيغت": "datastory.core.insights.Insight",
    "داتاستوري_كور_ينسيغتس_ينسيغت_إلى_قاموس": "datastory.core.insights.Insight.to_dict",
    "داتاستوري_كور_ينسيغتس_ينسيغت_بريوريتي": "datastory.core.insights.InsightPriority",
    "داتاستوري_كور_ينسيغتس_ينسيغت_نوع": "datastory.core.insights.InsightType",
    "داتاستوري_كور_ينسيغتس_ينسيغت_يكستراكتور": "datastory.core.insights.InsightExtractor",
    "داتاستوري_كور_ينسيغتس_ينسيغت_يكستراكتور_يكستراكت": "datastory.core.insights.InsightExtractor.extract",
    "داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير": "datastory.loaders.data_loader.DataLoader",
    "داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير_جلب_سوبورتيد_فورماتس": "datastory.loaders.data_loader.DataLoader.get_supported_formats",
    "داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير_حمّل": "datastory.loaders.data_loader.DataLoader.load",
    "داتاستوري_نارات": "datastory.narrate",
    "داتاستوري_ناراتيون_جينيراتور_ناراتيف_جينيراتور": "datastory.narration.generator.NarrativeGenerator",
    "داتاستوري_ناراتيون_جينيراتور_ناراتيف_جينيراتور_جينيرات": "datastory.narration.generator.NarrativeGenerator.generate",
    "داتاستوري_وتيلس_هيلبيرس_بلوراليز": "datastory.utils.helpers.pluralize",
    "داتاستوري_وتيلس_هيلبيرس_ترونكات_نص": "datastory.utils.helpers.truncate_text",
    "داتاستوري_وتيلس_هيلبيرس_ساف_ديفيد": "datastory.utils.helpers.safe_divide",
    "داتاستوري_وتيلس_هيلبيرس_فورمات_بيرسينتاج": "datastory.utils.helpers.format_percentage",
    "داتاستوري_وتيلس_هيلبيرس_فورمات_تاريخ": "datastory.utils.helpers.format_date",
    "داتاستوري_وتيلس_هيلبيرس_فورمات_رقم": "datastory.utils.helpers.format_number",
    "داتاستوري_وتيلس_هيلبيرس_كالكولات_بيرسينتاج_تشانج": "datastory.utils.helpers.calculate_percentage_change",
    "داتاستوري_وتيلس_هيلبيرس_كلين_كولومن_اسم": "datastory.utils.helpers.clean_column_name",
}

DATASTORY_AI_CONSTS = {
}

IMPORT_MODULES = ['datastory', 'datastory.core.analyzer', 'datastory.core.insights', 'datastory.formatters.report_formatter', 'datastory.loaders.data_loader', 'datastory.narration.generator', 'datastory.utils.helpers']
IMPORT_CHECK = r"(?<![\w.])(?:datastory)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATASTORY_AI_HELP = [
    "# datastory_ai - مكتبة datastory للغة APL",
]

_DATASTORY_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datastory_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATASTORY_AI_CONSTS:
        return DATASTORY_AI_CONSTS[word]
    if word in DATASTORY_AI_FUNCS:
        return DATASTORY_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATASTORY_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATASTORY_AI_TOKEN.sub(_datastory_ai_replace, text)
