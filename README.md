# مكتبة salt_lint للغة APL

مكتبة saltlint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `saltlint`.

## التثبيت

```
عمار مكتبة تحميل salt_lint
```

أو من داخل مشروعك:

```apl
استورد saltlint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `saltlint`، فلازم تكون متسطبة:

```
pip install salt-lint
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 93، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سالتلينت_إعداد_سالت_لينت_إعداد_خطأ` | `saltlint.config.SaltLintConfigError` | دالة |
| `سالتلينت_إعداد_كونفيجوراتيون` | `saltlint.config.Configuration` | دالة |
| `سالتلينت_إعداد_كونفيجوراتيون_هل_ملف_يجنوريد` | `saltlint.config.Configuration.is_file_ignored` | دالة |
| `سالتلينت_روليس_SLS_ملف_اسم_رول_SLS_ملف_اسم_رول` | `saltlint.rules.SLSFileNameRule.SLSFileNameRule` | دالة |
| `سالتلينت_روليس_SLS_ملف_اسم_رول_SLS_ملف_اسم_رول_ماتشتيكست` | `saltlint.rules.SLSFileNameRule.SLSFileNameRule.matchtext` | دالة |
| `سالتلينت_روليس_تريلينج_وهيتيسباك_رول_تريلينج_وهيتيسباك_رول` | `saltlint.rules.TrailingWhitespaceRule.TrailingWhitespaceRule` | دالة |
| `سالتلينت_روليس_تريلينج_وهيتيسباك_رول_تريلينج_وهيتيسباك_رول_طابق` | `saltlint.rules.TrailingWhitespaceRule.TrailingWhitespaceRule.match` | دالة |
| `سالتلينت_روليس_تيبو_ريكوير_رول_تيبو_ريكوير_رول` | `saltlint.rules.TypoRequireRule.TypoRequireRule` | دالة |
| `سالتلينت_روليس_تيبو_ونتشانجيس_رول_تيبو_ونتشانجيس_رول` | `saltlint.rules.TypoOnchangesRule.TypoOnchangesRule` | دالة |
| `سالتلينت_روليس_جينجا_بيلار_جرينس_جلب_فورمات_رول_جينجا_بيلار_جرينس_جلب_فورمات_رول` | `saltlint.rules.JinjaPillarGrainsGetFormatRule.JinjaPillarGrainsGetFormatRule` | دالة |
| `سالتلينت_روليس_جينجا_بيلار_جرينس_جلب_فورمات_رول_جينجا_بيلار_جرينس_جلب_فورمات_رول_طابق` | `saltlint.rules.JinjaPillarGrainsGetFormatRule.JinjaPillarGrainsGetFormatRule.match` | دالة |
| `سالتلينت_روليس_جينجا_ستاتيمينت_يملك_سباسيس_رول_جينجا_ستاتيمينت_يملك_سباسيس_رول` | `saltlint.rules.JinjaStatementHasSpacesRule.JinjaStatementHasSpacesRule` | دالة |
| `سالتلينت_روليس_جينجا_ستاتيمينت_يملك_سباسيس_رول_جينجا_ستاتيمينت_يملك_سباسيس_رول_طابق` | `saltlint.rules.JinjaStatementHasSpacesRule.JinjaStatementHasSpacesRule.match` | دالة |
| `سالتلينت_روليس_جينجا_فاريابل_يملك_سباسيس_رول_جينجا_فاريابل_يملك_سباسيس_رول` | `saltlint.rules.JinjaVariableHasSpacesRule.JinjaVariableHasSpacesRule` | دالة |
| `سالتلينت_روليس_جينجا_فاريابل_يملك_سباسيس_رول_جينجا_فاريابل_يملك_سباسيس_رول_طابق` | `saltlint.rules.JinjaVariableHasSpacesRule.JinjaVariableHasSpacesRule.match` | دالة |
| `سالتلينت_روليس_جينجا_كومينت_يملك_سباسيس_رول_جينجا_كومينت_يملك_سباسيس_رول` | `saltlint.rules.JinjaCommentHasSpacesRule.JinjaCommentHasSpacesRule` | دالة |
| `سالتلينت_روليس_جينجا_كومينت_يملك_سباسيس_رول_جينجا_كومينت_يملك_سباسيس_رول_طابق` | `saltlint.rules.JinjaCommentHasSpacesRule.JinjaCommentHasSpacesRule.match` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_ابسينت_حالة_ديبريكاتيون_دوكير_ابسينت` | `saltlint.rules.StateDeprecationDockerAbsent.StateDeprecationDockerAbsent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_رونينج_حالة_ديبريكاتيون_دوكير_رونينج` | `saltlint.rules.StateDeprecationDockerRunning.StateDeprecationDockerRunning` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_ستوبيد_حالة_ديبريكاتيون_دوكير_ستوبيد` | `saltlint.rules.StateDeprecationDockerStopped.StateDeprecationDockerStopped` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_فولوم_ابسينت_حالة_ديبريكاتيون_دوكير_فولوم_ابسينت` | `saltlint.rules.StateDeprecationDockerVolumeAbsent.StateDeprecationDockerVolumeAbsent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_فولوم_بريسينت_حالة_ديبريكاتيون_دوكير_فولوم_بريسينت` | `saltlint.rules.StateDeprecationDockerVolumePresent.StateDeprecationDockerVolumePresent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_مود_واتش_حالة_ديبريكاتيون_دوكير_مود_واتش` | `saltlint.rules.StateDeprecationDockerModWatch.StateDeprecationDockerModWatch` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_نيتورك_ابسينت_حالة_ديبريكاتيون_دوكير_نيتورك_ابسينت` | `saltlint.rules.StateDeprecationDockerNetworkAbsent.StateDeprecationDockerNetworkAbsent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_نيتورك_بريسينت_حالة_ديبريكاتيون_دوكير_نيتورك_بريسينت` | `saltlint.rules.StateDeprecationDockerNetworkPresent.StateDeprecationDockerNetworkPresent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_يماج_ابسينت_حالة_ديبريكاتيون_دوكير_يماج_ابسينت` | `saltlint.rules.StateDeprecationDockerImageAbsent.StateDeprecationDockerImageAbsent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_دوكير_يماج_بريسينت_حالة_ديبريكاتيون_دوكير_يماج_بريسينت` | `saltlint.rules.StateDeprecationDockerImagePresent.StateDeprecationDockerImagePresent` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_ريفيرتيد_رول_حالة_ديبريكاتيون_فيرت_ريفيرتيد_رول` | `saltlint.rules.StateDeprecationVirtRevertedRule.StateDeprecationVirtRevertedRule` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_سافيد_رول_حالة_ديبريكاتيون_فيرت_سافيد_رول` | `saltlint.rules.StateDeprecationVirtSavedRule.StateDeprecationVirtSavedRule` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_فيرت_ونبويريد_رول_حالة_ديبريكاتيون_فيرت_ونبويريد_رول` | `saltlint.rules.StateDeprecationVirtUnpoweredRule.StateDeprecationVirtUnpoweredRule` | دالة |
| `سالتلينت_روليس_حالة_ديبريكاتيون_يلاستيكسيرتش_فهرس_رول_حالة_ديبريكاتيون_يلاستيكسيرتش_فهرس_رول` | `saltlint.rules.StateDeprecationElasticsearchIndexRule.StateDeprecationElasticsearchIndexRule` | دالة |
| `سالتلينت_روليس_سطر_تو_لونج_رول_سطر_تو_لونج_رول` | `saltlint.rules.LineTooLongRule.LineTooLongRule` | دالة |
| `سالتلينت_روليس_سطر_تو_لونج_رول_سطر_تو_لونج_رول_طابق` | `saltlint.rules.LineTooLongRule.LineTooLongRule.match` | دالة |
| `سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_كمد_انتظار_ريكوميند_رول` | `saltlint.rules.CmdWaitRecommendRule.CmdWaitRecommendRule` | دالة |
| `سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_كمد_انتظار_ريكوميند_رول_طابق` | `saltlint.rules.CmdWaitRecommendRule.CmdWaitRecommendRule.match` | دالة |
| `سالتلينت_روليس_كمد_شغّل_كويت_رول_كمد_شغّل_كويت_رول` | `saltlint.rules.CmdRunQuietRule.CmdRunQuietRule` | دالة |
| `سالتلينت_روليس_كمد_شغّل_كويت_رول_كمد_شغّل_كويت_رول_ماتشتيكست` | `saltlint.rules.CmdRunQuietRule.CmdRunQuietRule.matchtext` | دالة |
| `سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_ملف_نمط_كوتاتيون_رول` | `saltlint.rules.FileModeQuotationRule.FileModeQuotationRule` | دالة |
| `سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_ملف_نمط_كوتاتيون_رول_طابق` | `saltlint.rules.FileModeQuotationRule.FileModeQuotationRule.match` | دالة |
| `سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_ملف_نمط_ليدينج_زيرو_رول` | `saltlint.rules.FileModeLeadingZeroRule.FileModeLeadingZeroRule` | دالة |
| `سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_ملف_نمط_ليدينج_زيرو_رول_طابق` | `saltlint.rules.FileModeLeadingZeroRule.FileModeLeadingZeroRule.match` | دالة |
| `سالتلينت_روليس_ملف_يكستينسيون_رول_ملف_يكستينسيون_رول` | `saltlint.rules.FileExtensionRule.FileExtensionRule` | دالة |
| `سالتلينت_روليس_ملف_يكستينسيون_رول_ملف_يكستينسيون_رول_ماتشتيكست` | `saltlint.rules.FileExtensionRule.FileExtensionRule.matchtext` | دالة |
| `سالتلينت_روليس_نو_تابس_رول_نو_تابس_رول` | `saltlint.rules.NoTabsRule.NoTabsRule` | دالة |
| `سالتلينت_روليس_نو_تابس_رول_نو_تابس_رول_طابق` | `saltlint.rules.NoTabsRule.NoTabsRule.match` | دالة |
| `سالتلينت_روليس_نو_يريجولار_سباسيس_رول_نو_يريجولار_سباسيس_رول` | `saltlint.rules.NoIrregularSpacesRule.NoIrregularSpacesRule` | دالة |
| `سالتلينت_روليس_نو_يريجولار_سباسيس_رول_نو_يريجولار_سباسيس_رول_طابق` | `saltlint.rules.NoIrregularSpacesRule.NoIrregularSpacesRule.match` | دالة |
| `سالتلينت_روليس_نيستيد_قاموس_رول_نيستيد_قاموس_رول` | `saltlint.rules.NestedDictRule.NestedDictRule` | دالة |
| `سالتلينت_روليس_نيستيد_قاموس_رول_نيستيد_قاموس_رول_ماتشتيكست` | `saltlint.rules.NestedDictRule.NestedDictRule.matchtext` | دالة |
| `سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_يامل_يملك_وكتال_قيمة_رول` | `saltlint.rules.YamlHasOctalValueRule.YamlHasOctalValueRule` | دالة |
| `سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_يامل_يملك_وكتال_قيمة_رول_طابق` | `saltlint.rules.YamlHasOctalValueRule.YamlHasOctalValueRule.match` | دالة |
| `سالتلينت_فورماتيرس_أساس_أساس_فورماتير` | `saltlint.formatters.base.BaseFormatter` | دالة |
| `سالتلينت_فورماتيرس_أساس_أساس_فورماتير_بروسيس` | `saltlint.formatters.base.BaseFormatter.process` | دالة |
| `سالتلينت_فورماتيرس_أساس_أساس_فورماتير_جلب_كولورس` | `saltlint.formatters.base.BaseFormatter.get_colors` | دالة |
| `سالتلينت_فورماتيرس_أساس_أساس_فورماتير_فورمات` | `saltlint.formatters.base.BaseFormatter.format` | دالة |
| `سالتلينت_فورماتيرس_افتراضي_فورماتير` | `saltlint.formatters.default.Formatter` | دالة |
| `سالتلينت_فورماتيرس_افتراضي_فورماتير_فورمات` | `saltlint.formatters.default.Formatter.format` | دالة |
| `سالتلينت_فورماتيرس_جسون_جسون_فورماتير` | `saltlint.formatters.json.JsonFormatter` | دالة |
| `سالتلينت_فورماتيرس_جسون_جسون_فورماتير_بروسيس` | `saltlint.formatters.json.JsonFormatter.process` | دالة |
| `سالتلينت_فورماتيرس_جسون_جسون_فورماتير_فورمات` | `saltlint.formatters.json.JsonFormatter.format` | دالة |
| `سالتلينت_فورماتيرس_سيفيريتي_سيفيريتي_فورماتير` | `saltlint.formatters.severity.SeverityFormatter` | دالة |
| `سالتلينت_فورماتيرس_سيفيريتي_سيفيريتي_فورماتير_فورمات` | `saltlint.formatters.severity.SeverityFormatter.format` | دالة |
| `سالتلينت_كلي_رتّب_بروبليمس` | `saltlint.cli.sort_problems` | دالة |
| `سالتلينت_كلي_شغّل` | `saltlint.cli.run` | دالة |
| `سالتلينت_كلي_ينيت_ارجومينت_بارسير` | `saltlint.cli.init_argument_parser` | دالة |
| `سالتلينت_كلي_ينيتياليز_فورماتير` | `saltlint.cli.initialize_formatter` | دالة |
| `سالتلينت_لينتير_رول_تيبوجرافيكال_خطأ_رول` | `saltlint.linter.rule.TypographicalErrorRule` | دالة |
| `سالتلينت_لينتير_رول_تيبوجرافيكال_خطأ_رول_طابق` | `saltlint.linter.rule.TypographicalErrorRule.match` | دالة |
| `سالتلينت_لينتير_رول_جينجا_رول` | `saltlint.linter.rule.JinjaRule` | دالة |
| `سالتلينت_لينتير_رول_جينجا_رول_ماتشلينيس` | `saltlint.linter.rule.JinjaRule.matchlines` | دالة |
| `سالتلينت_لينتير_رول_ديبريكاتيون_رول` | `saltlint.linter.rule.DeprecationRule` | دالة |
| `سالتلينت_لينتير_رول_ديبريكاتيون_رول_طابق` | `saltlint.linter.rule.DeprecationRule.match` | دالة |
| `سالتلينت_لينتير_رول_رول` | `saltlint.linter.rule.Rule` | دالة |
| `سالتلينت_لينتير_رول_رول_فيربوس` | `saltlint.linter.rule.Rule.verbose` | دالة |
| `سالتلينت_لينتير_رول_رول_ماتشفولتيكست` | `saltlint.linter.rule.Rule.matchfulltext` | دالة |
| `سالتلينت_لينتير_رول_رول_ماتشلينيس` | `saltlint.linter.rule.Rule.matchlines` | دالة |
| `سالتلينت_لينتير_رول_رول_هل_فاليد_لانجواج` | `saltlint.linter.rule.Rule.is_valid_language` | دالة |
| `سالتلينت_لينتير_رول_رول_ونجينجا` | `saltlint.linter.rule.Rule.unjinja` | دالة |
| `سالتلينت_لينتير_رونير_رونير` | `saltlint.linter.runner.Runner` | دالة |
| `سالتلينت_لينتير_رونير_رونير_شغّل` | `saltlint.linter.runner.Runner.run` | دالة |
| `سالتلينت_لينتير_رونير_رونير_هل_الريدي_تشيكيد` | `saltlint.linter.runner.Runner.is_already_checked` | دالة |
| `سالتلينت_لينتير_رونير_رونير_هل_يكسكلوديد` | `saltlint.linter.runner.Runner.is_excluded` | دالة |
| `سالتلينت_لينتير_طابق_طابق` | `saltlint.linter.match.Match` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون` | `saltlint.linter.collection.RulesCollection` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_إنشاء_فروم_ديريكتوري` | `saltlint.linter.collection.RulesCollection.create_from_directory` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_ريجيستير` | `saltlint.linter.collection.RulesCollection.register` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_شغّل` | `saltlint.linter.collection.RulesCollection.run` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_ليستاجس` | `saltlint.linter.collection.RulesCollection.listtags` | دالة |
| `سالتلينت_لينتير_كوليكتيون_روليس_كوليكتيون_مدّد` | `saltlint.linter.collection.RulesCollection.extend` | دالة |
| `سالتلينت_وتيلس_جلب_رول_سكيبس_فروم_سطر` | `saltlint.utils.get_rule_skips_from_line` | دالة |
| `سالتلينت_وتيلس_جلب_رول_سكيبس_فروم_نص` | `saltlint.utils.get_rule_skips_from_text` | دالة |
| `سالتلينت_وتيلس_جلب_ملف_نوع` | `saltlint.utils.get_file_type` | دالة |
| `سالتلينت_وتيلس_حمّل_بلوجينس` | `saltlint.utils.load_plugins` | دالة |
| `سالتلينت_NAME` | `saltlint.NAME` | ثابت |
| `سالتلينت_ديسكريبتيون` | `saltlint.DESCRIPTION` | ثابت |
| `سالتلينت_روليس_SLS_ملف_اسم_رول_لانجواج_SLS` | `saltlint.rules.SLSFileNameRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_كمد_انتظار_ريكوميند_رول_لانجواج_SLS` | `saltlint.rules.CmdWaitRecommendRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_كمد_شغّل_كويت_رول_لانجواج_SLS` | `saltlint.rules.CmdRunQuietRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_ملف_نمط_كوتاتيون_رول_لانجواج_SLS` | `saltlint.rules.FileModeQuotationRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_ملف_نمط_ليدينج_زيرو_رول_لانجواج_SLS` | `saltlint.rules.FileModeLeadingZeroRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_نو_تابس_رول_لانجواج_SLS` | `saltlint.rules.NoTabsRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_نيستيد_قاموس_رول_لانجواج_SLS` | `saltlint.rules.NestedDictRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_روليس_يامل_يملك_وكتال_قيمة_رول_لانجواج_SLS` | `saltlint.rules.YamlHasOctalValueRule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_فيرسيون` | `saltlint.VERSION` | ثابت |
| `سالتلينت_كلي_NAME` | `saltlint.cli.NAME` | ثابت |
| `سالتلينت_كلي_ديسكريبتيون` | `saltlint.cli.DESCRIPTION` | ثابت |
| `سالتلينت_كلي_فيرسيون` | `saltlint.cli.VERSION` | ثابت |
| `سالتلينت_لينتير_رول_لانجواج_JINJA` | `saltlint.linter.rule.LANGUAGE_JINJA` | ثابت |
| `سالتلينت_لينتير_رول_لانجواج_SLS` | `saltlint.linter.rule.LANGUAGE_SLS` | ثابت |
| `سالتلينت_وتيلس_لانجواج_JINJA` | `saltlint.utils.LANGUAGE_JINJA` | ثابت |
| `سالتلينت_وتيلس_لانجواج_SLS` | `saltlint.utils.LANGUAGE_SLS` | ثابت |
