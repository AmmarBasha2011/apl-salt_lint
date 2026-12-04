"""مولّد تلقائياً — مكتبة salt_lint لـ APL.

مكتبة saltlint للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية saltlint، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SALT_LINT_FUNCS = {
    "سالتلينت_إعداد_سالت_لينت_إعداد_خطأ": "saltlint.config.SaltLintConfigError",
    "سالتلينت_إعداد_كونفيجوراتيون": "saltlint.config.Configuration",
    "سالتلينت_إعداد_كونفيجوراتيون_هل_ملف_يجنوريد": "saltlint.config.Configuration.is_file_ignored",
    "سالتلينت_روليس_SLS_ملف_اسم_رول_SLS_ملف_اسم_رول": "saltlint.rules.SLSFileNameRule.SLSFileNameRule",
    "سالتلينت_روليس_SLS_ملف_اسم_رول_SLS_ملف_اسم_رول_ماتشتيكست": "saltlint.rules.SLSFileNameRule.SLSFileNameRule.matchtext",
    "سالتلينت_روليس_تريلينج_وهيتيسباك_رول_تريلينج_وهيتيسباك_رول": "saltlint.rules.TrailingWhitespaceRule.TrailingWhitespaceRule",
    "سالتلينت_روليس_تريلينج_وهيتيسباك_رول_تريلينج_وهيتيسباك_رول_طابق": "saltlint.rules.TrailingWhitespaceRule.TrailingWhitespaceRule.match",
    "سالتلينت_روليس_تيبو_ريكوير_رول_تيبو_ريكوير_رول": "saltlint.rules.TypoRequireRule.TypoRequireRule",
    "سالتلينت_روليس_تيبو_ونتشانجيس_رول_تيبو_ونتشانجيس_رول": "saltlint.rules.TypoOnchangesRule.TypoOnchangesRule",
    "سالتلينت_روليس_جينجا_بيلار_جرينس_جلب_فورمات_رول_جينجا_بيلار_جرينس_جلب_فورمات_رول": "saltlint.rules.JinjaPillarGrainsGetFormatRule.JinjaPillarGrainsGetFormatRule",
    "سالتلينت_روليس_جينجا_بيلار_جرينس_جلب_فورمات_رول_جينجا_بيلار_جرينس_جلب_فورمات_رول_طابق": "saltlint.rules.JinjaPillarGrainsGetFormatRule.JinjaPillarGrainsGetFormatRule.match",
    "سالتلينت_روليس_جينجا_ستاتيمينت_يملك_سباسيس_رول_جينجا_ستاتيمينت_يملك_سباسيس_رول": "saltlint.rules.JinjaStatementHasSpacesRule.JinjaStatementHasSpacesRule",
    "سالتلينت_روليس_جينجا_ستاتيمينت_يملك_سباسيس_رول_جينجا_ستاتيمينت_يملك_سباسيس_رول_طابق": "saltlint.rules.JinjaStatementHasSpacesRule.JinjaStatementHasSpacesRule.match",
    "سالتلينت_روليس_جينجا_فاريابل_يملك_سباسيس_رول_جينجا_فاريابل_يملك_سباسيس_رول": "saltlint.rules.JinjaVariableHasSpacesRule.JinjaVariableHasSpacesRule",
    "سالتلينت_روليس_جينجا_فاريابل_يملك_سباسيس_رول_جينجا_فاريابل_يملك_سباسيس_رول_طابق": "saltlint.rules.JinjaVariableHasSpacesRule.JinjaVariableHasSpacesRule.match",
    "سالتلينت_روليس_جينجا_كومينت_يملك_سباسيس_رول_جينجا_كومينت_يملك_سباسيس_رول": "saltlint.rules.JinjaCommentHasSpacesRule.JinjaCommentHasSpacesRule",
    "سالتلينت_روليس_جينجا_كومينت_يملك_سباسيس_رول_جينجا_كومينت_يملك_سباسيس_رول_طابق": "saltlint.rules.JinjaCommentHasSpacesRule.JinjaCommentHasSpacesRule.match",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_ابسينت_حالة_ديبريكاتيون_دوكير_ابسينت": "saltlint.rules.StateDeprecationDockerAbsent.StateDeprecationDockerAbsent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_رونينج_حالة_ديبريكاتيون_دوكير_رونينج": "saltlint.rules.StateDeprecationDockerRunning.StateDeprecationDockerRunning",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_ستوبيد_حالة_ديبريكاتيون_دوكير_ستوبيد": "saltlint.rules.StateDeprecationDockerStopped.StateDeprecationDockerStopped",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_فولوم_ابسينت_حالة_ديبريكاتيون_دوكير_فولوم_ابسينت": "saltlint.rules.StateDeprecationDockerVolumeAbsent.StateDeprecationDockerVolumeAbsent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_فولوم_بريسينت_حالة_ديبريكاتيون_دوكير_فولوم_بريسينت": "saltlint.rules.StateDeprecationDockerVolumePresent.StateDeprecationDockerVolumePresent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_مود_واتش_حالة_ديبريكاتيون_دوكير_مود_واتش": "saltlint.rules.StateDeprecationDockerModWatch.StateDeprecationDockerModWatch",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_نيتورك_ابسينت_حالة_ديبريكاتيون_دوكير_نيتورك_ابسينت": "saltlint.rules.StateDeprecationDockerNetworkAbsent.StateDeprecationDockerNetworkAbsent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_نيتورك_بريسينت_حالة_ديبريكاتيون_دوكير_نيتورك_بريسينت": "saltlint.rules.StateDeprecationDockerNetworkPresent.StateDeprecationDockerNetworkPresent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_يماج_ابسينت_حالة_ديبريكاتيون_دوكير_يماج_ابسينت": "saltlint.rules.StateDeprecationDockerImageAbsent.StateDeprecationDockerImageAbsent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_يماج_بريسينت_حالة_ديبريكاتيون_دوكير_يماج_بريسينت": "saltlint.rules.StateDeprecationDockerImagePresent.StateDeprecationDockerImagePresent",
    "سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_ريفيرتيد_رول_حالة_ديبريكاتيون_فيرت_ريفيرتيد_رول": "saltlint.rules.StateDeprecationVirtRevertedRule.StateDeprecationVirtRevertedRule",
    "سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_سافيد_رول_حالة_ديبريكاتيون_فيرت_سافيد_رول": "saltlint.rules.StateDeprecationVirtSavedRule.StateDeprecationVirtSavedRule",
    "سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_ونبويريد_رول_حالة_ديبريكاتيون_فيرت_ونبويريد_رول": "saltlint.rules.StateDeprecationVirtUnpoweredRule.StateDeprecationVirtUnpoweredRule",
    "سالتلينت_روليس_حالة_ديبريكاتيون_يلاستيكسيرتش_فهرس_رول_حالة_ديبريكاتيون_يلاستيكسيرتش_فهرس_رول": "saltlint.rules.StateDeprecationElasticsearchIndexRule.StateDeprecationElasticsearchIndexRule",
    "سالتلينت_روليس_سطر_تو_لونج_رول_سطر_تو_لونج_رول": "saltlint.rules.LineTooLongRule.LineTooLongRule",
    "سالتلينت_روليس_سطر_تو_لونج_رول_سطر_تو_لونج_رول_طابق": "saltlint.rules.LineTooLongRule.LineTooLongRule.match",
    "سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_كمد_انتظار_ريكوميند_رول": "saltlint.rules.CmdWaitRecommendRule.CmdWaitRecommendRule",
    "سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_كمد_انتظار_ريكوميند_رول_طابق": "saltlint.rules.CmdWaitRecommendRule.CmdWaitRecommendRule.match",
    "سالتلينت_روليس_كمد_شغّل_كويت_رول_كمد_شغّل_كويت_رول": "saltlint.rules.CmdRunQuietRule.CmdRunQuietRule",
    "سالتلينت_روليس_كمد_شغّل_كويت_رول_كمد_شغّل_كويت_رول_ماتشتيكست": "saltlint.rules.CmdRunQuietRule.CmdRunQuietRule.matchtext",
    "سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_ملف_نمط_كوتاتيون_رول": "saltlint.rules.FileModeQuotationRule.FileModeQuotationRule",
    "سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_ملف_نمط_كوتاتيون_رول_طابق": "saltlint.rules.FileModeQuotationRule.FileModeQuotationRule.match",
    "سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_ملف_نمط_ليدينج_زيرو_رول": "saltlint.rules.FileModeLeadingZeroRule.FileModeLeadingZeroRule",
    "سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_ملف_نمط_ليدينج_زيرو_رول_طابق": "saltlint.rules.FileModeLeadingZeroRule.FileModeLeadingZeroRule.match",
    "سالتلينت_روليس_ملف_يكستينسيون_رول_ملف_يكستينسيون_رول": "saltlint.rules.FileExtensionRule.FileExtensionRule",
    "سالتلينت_روليس_ملف_يكستينسيون_رول_ملف_يكستينسيون_رول_ماتشتيكست": "saltlint.rules.FileExtensionRule.FileExtensionRule.matchtext",
    "سالتلينت_روليس_نو_تابس_رول_نو_تابس_رول": "saltlint.rules.NoTabsRule.NoTabsRule",
    "سالتلينت_روليس_نو_تابس_رول_نو_تابس_رول_طابق": "saltlint.rules.NoTabsRule.NoTabsRule.match",
    "سالتلينت_روليس_نو_يريجولار_سباسيس_رول_نو_يريجولار_سباسيس_رول": "saltlint.rules.NoIrregularSpacesRule.NoIrregularSpacesRule",
    "سالتلينت_روليس_نو_يريجولار_سباسيس_رول_نو_يريجولار_سباسيس_رول_طابق": "saltlint.rules.NoIrregularSpacesRule.NoIrregularSpacesRule.match",
    "سالتلينت_روليس_نيستيد_قاموس_رول_نيستيد_قاموس_رول": "saltlint.rules.NestedDictRule.NestedDictRule",
    "سالتلينت_روليس_نيستيد_قاموس_رول_نيستيد_قاموس_رول_ماتشتيكست": "saltlint.rules.NestedDictRule.NestedDictRule.matchtext",
    "سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_يامل_يملك_وكتال_قيمة_رول": "saltlint.rules.YamlHasOctalValueRule.YamlHasOctalValueRule",
    "سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_يامل_يملك_وكتال_قيمة_رول_طابق": "saltlint.rules.YamlHasOctalValueRule.YamlHasOctalValueRule.match",
    "سالتلينت_فورماتيرس_أساس_أساس_فورماتير": "saltlint.formatters.base.BaseFormatter",
    "سالتلينت_فورماتيرس_أساس_أساس_فورماتير_بروسيس": "saltlint.formatters.base.BaseFormatter.process",
    "سالتلينت_فورماتيرس_أساس_أساس_فورماتير_جلب_كولورس": "saltlint.formatters.base.BaseFormatter.get_colors",
    "سالتلينت_فورماتيرس_أساس_أساس_فورماتير_فورمات": "saltlint.formatters.base.BaseFormatter.format",
    "سالتلينت_فورماتيرس_افتراضي_فورماتير": "saltlint.formatters.default.Formatter",
    "سالتلينت_فورماتيرس_افتراضي_فورماتير_فورمات": "saltlint.formatters.default.Formatter.format",
    "سالتلينت_فورماتيرس_جسون_جسون_فورماتير": "saltlint.formatters.json.JsonFormatter",
    "سالتلينت_فورماتيرس_جسون_جسون_فورماتير_بروسيس": "saltlint.formatters.json.JsonFormatter.process",
    "سالتلينت_فورماتيرس_جسون_جسون_فورماتير_فورمات": "saltlint.formatters.json.JsonFormatter.format",
    "سالتلينت_فورماتيرس_سيفيريتي_سيفيريتي_فورماتير": "saltlint.formatters.severity.SeverityFormatter",
    "سالتلينت_فورماتيرس_سيفيريتي_سيفيريتي_فورماتير_فورمات": "saltlint.formatters.severity.SeverityFormatter.format",
    "سالتلينت_كلي_رتّب_بروبليمس": "saltlint.cli.sort_problems",
    "سالتلينت_كلي_شغّل": "saltlint.cli.run",
    "سالتلينت_كلي_ينيت_ارجومينت_بارسير": "saltlint.cli.init_argument_parser",
    "سالتلينت_كلي_ينيتياليز_فورماتير": "saltlint.cli.initialize_formatter",
    "سالتلينت_لينتير_رول_تيبوجرافيكال_خطأ_رول": "saltlint.linter.rule.TypographicalErrorRule",
    "سالتلينت_لينتير_رول_تيبوجرافيكال_خطأ_رول_طابق": "saltlint.linter.rule.TypographicalErrorRule.match",
    "سالتلينت_لينتير_رول_جينجا_رول": "saltlint.linter.rule.JinjaRule",
    "سالتلينت_لينتير_رول_جينجا_رول_ماتشلينيس": "saltlint.linter.rule.JinjaRule.matchlines",
    "سالتلينت_لينتير_رول_ديبريكاتيون_رول": "saltlint.linter.rule.DeprecationRule",
    "سالتلينت_لينتير_رول_ديبريكاتيون_رول_طابق": "saltlint.linter.rule.DeprecationRule.match",
    "سالتلينت_لينتير_رول_رول": "saltlint.linter.rule.Rule",
    "سالتلينت_لينتير_رول_رول_فيربوس": "saltlint.linter.rule.Rule.verbose",
    "سالتلينت_لينتير_رول_رول_ماتشفولتيكست": "saltlint.linter.rule.Rule.matchfulltext",
    "سالتلينت_لينتير_رول_رول_ماتشلينيس": "saltlint.linter.rule.Rule.matchlines",
    "سالتلينت_لينتير_رول_رول_هل_فاليد_لانجواج": "saltlint.linter.rule.Rule.is_valid_language",
    "سالتلينت_لينتير_رول_رول_ونجينجا": "saltlint.linter.rule.Rule.unjinja",
    "سالتلينت_لينتير_رونير_رونير": "saltlint.linter.runner.Runner",
    "سالتلينت_لينتير_رونير_رونير_شغّل": "saltlint.linter.runner.Runner.run",
    "سالتلينت_لينتير_رونير_رونير_هل_الريدي_تشيكيد": "saltlint.linter.runner.Runner.is_already_checked",
    "سالتلينت_لينتير_رونير_رونير_هل_يكسكلوديد": "saltlint.linter.runner.Runner.is_excluded",
    "سالتلينت_لينتير_طابق_طابق": "saltlint.linter.match.Match",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون": "saltlint.linter.collection.RulesCollection",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_إنشاء_فروم_ديريكتوري": "saltlint.linter.collection.RulesCollection.create_from_directory",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_ريجيستير": "saltlint.linter.collection.RulesCollection.register",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_شغّل": "saltlint.linter.collection.RulesCollection.run",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_ليستاجس": "saltlint.linter.collection.RulesCollection.listtags",
    "سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_مدّد": "saltlint.linter.collection.RulesCollection.extend",
    "سالتلينت_وتيلس_جلب_رول_سكيبس_فروم_سطر": "saltlint.utils.get_rule_skips_from_line",
    "سالتلينت_وتيلس_جلب_رول_سكيبس_فروم_نص": "saltlint.utils.get_rule_skips_from_text",
    "سالتلينت_وتيلس_جلب_ملف_نوع": "saltlint.utils.get_file_type",
    "سالتلينت_وتيلس_حمّل_بلوجينس": "saltlint.utils.load_plugins",
}

SALT_LINT_CONSTS = {
    "سالتلينت_NAME": "saltlint.NAME",
    "سالتلينت_ديسكريبتيون": "saltlint.DESCRIPTION",
    "سالتلينت_روليس_SLS_ملف_اسم_رول_لانجواج_SLS": "saltlint.rules.SLSFileNameRule.LANGUAGE_SLS",
    "سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_لانجواج_SLS": "saltlint.rules.CmdWaitRecommendRule.LANGUAGE_SLS",
    "سالتلينت_روليس_كمد_شغّل_كويت_رول_لانجواج_SLS": "saltlint.rules.CmdRunQuietRule.LANGUAGE_SLS",
    "سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_لانجواج_SLS": "saltlint.rules.FileModeQuotationRule.LANGUAGE_SLS",
    "سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_لانجواج_SLS": "saltlint.rules.FileModeLeadingZeroRule.LANGUAGE_SLS",
    "سالتلينت_روليس_نو_تابس_رول_لانجواج_SLS": "saltlint.rules.NoTabsRule.LANGUAGE_SLS",
    "سالتلينت_روليس_نيستيد_قاموس_رول_لانجواج_SLS": "saltlint.rules.NestedDictRule.LANGUAGE_SLS",
    "سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_لانجواج_SLS": "saltlint.rules.YamlHasOctalValueRule.LANGUAGE_SLS",
    "سالتلينت_فيرسيون": "saltlint.VERSION",
    "سالتلينت_كلي_NAME": "saltlint.cli.NAME",
    "سالتلينت_كلي_ديسكريبتيون": "saltlint.cli.DESCRIPTION",
    "سالتلينت_كلي_فيرسيون": "saltlint.cli.VERSION",
    "سالتلينت_لينتير_رول_لانجواج_JINJA": "saltlint.linter.rule.LANGUAGE_JINJA",
    "سالتلينت_لينتير_رول_لانجواج_SLS": "saltlint.linter.rule.LANGUAGE_SLS",
    "سالتلينت_وتيلس_لانجواج_JINJA": "saltlint.utils.LANGUAGE_JINJA",
    "سالتلينت_وتيلس_لانجواج_SLS": "saltlint.utils.LANGUAGE_SLS",
}

IMPORT_MODULES = ['saltlint', 'saltlint.cli', 'saltlint.config', 'saltlint.formatters.base', 'saltlint.formatters.default', 'saltlint.formatters.json', 'saltlint.formatters.severity', 'saltlint.linter.collection', 'saltlint.linter.match', 'saltlint.linter.rule', 'saltlint.linter.runner', 'saltlint.rules.CmdRunQuietRule', 'saltlint.rules.CmdWaitRecommendRule', 'saltlint.rules.FileExtensionRule', 'saltlint.rules.FileModeLeadingZeroRule', 'saltlint.rules.FileModeQuotationRule', 'saltlint.rules.JinjaCommentHasSpacesRule', 'saltlint.rules.JinjaPillarGrainsGetFormatRule', 'saltlint.rules.JinjaStatementHasSpacesRule', 'saltlint.rules.JinjaVariableHasSpacesRule', 'saltlint.rules.LineTooLongRule', 'saltlint.rules.NestedDictRule', 'saltlint.rules.NoIrregularSpacesRule', 'saltlint.rules.NoTabsRule', 'saltlint.rules.SLSFileNameRule', 'saltlint.rules.StateDeprecationDockerAbsent', 'saltlint.rules.StateDeprecationDockerImageAbsent', 'saltlint.rules.StateDeprecationDockerImagePresent', 'saltlint.rules.StateDeprecationDockerModWatch', 'saltlint.rules.StateDeprecationDockerNetworkAbsent', 'saltlint.rules.StateDeprecationDockerNetworkPresent', 'saltlint.rules.StateDeprecationDockerRunning', 'saltlint.rules.StateDeprecationDockerStopped', 'saltlint.rules.StateDeprecationDockerVolumeAbsent', 'saltlint.rules.StateDeprecationDockerVolumePresent', 'saltlint.rules.StateDeprecationElasticsearchIndexRule', 'saltlint.rules.StateDeprecationVirtRevertedRule', 'saltlint.rules.StateDeprecationVirtSavedRule', 'saltlint.rules.StateDeprecationVirtUnpoweredRule', 'saltlint.rules.TrailingWhitespaceRule', 'saltlint.rules.TypoOnchangesRule', 'saltlint.rules.TypoRequireRule', 'saltlint.rules.YamlHasOctalValueRule', 'saltlint.utils']
IMPORT_CHECK = r"(?<![\w.])(?:saltlint)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SALT_LINT_HELP = [
    "# salt_lint - مكتبة saltlint للغة APL",
]

_SALT_LINT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _salt_lint_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SALT_LINT_CONSTS:
        return SALT_LINT_CONSTS[word]
    if word in SALT_LINT_FUNCS:
        return SALT_LINT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SALT_LINT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SALT_LINT_TOKEN.sub(_salt_lint_replace, text)
