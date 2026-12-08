# مكتبة datastory_ai للغة APL

مكتبة datastory للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datastory`.

## التثبيت

```
عمار مكتبة تحميل datastory_ai
```

أو من داخل مشروعك:

```apl
استورد datastory
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datastory`، فلازم تكون متسطبة:

```
pip install datastory-ai
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتاستوري_بيانات_ستوري` | `datastory.DataStory` | دالة |
| `داتاستوري_بيانات_ستوري_اناليز` | `datastory.DataStory.analyze` | دالة |
| `داتاستوري_بيانات_ستوري_جينيرات_ناراتيف` | `datastory.DataStory.generate_narrative` | دالة |
| `داتاستوري_بيانات_ستوري_حمّل` | `datastory.DataStory.load` | دالة |
| `داتاستوري_بيانات_ستوري_يكسبورت` | `datastory.DataStory.export` | دالة |
| `داتاستوري_بيانات_ستوري_يكستراكت_ينسيغتس` | `datastory.DataStory.extract_insights` | دالة |
| `داتاستوري_فورماتيرس_ريبورت_فورماتير_ريبورت_فورماتير` | `datastory.formatters.report_formatter.ReportFormatter` | دالة |
| `داتاستوري_فورماتيرس_ريبورت_فورماتير_ريبورت_فورماتير_يكسبورت` | `datastory.formatters.report_formatter.ReportFormatter.export` | دالة |
| `داتاستوري_كور_اناليزير_بيانات_اناليزير` | `datastory.core.analyzer.DataAnalyzer` | دالة |
| `داتاستوري_كور_اناليزير_بيانات_اناليزير_اناليز` | `datastory.core.analyzer.DataAnalyzer.analyze` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت` | `datastory.core.insights.Insight` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت_إلى_قاموس` | `datastory.core.insights.Insight.to_dict` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت_بريوريتي` | `datastory.core.insights.InsightPriority` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت_نوع` | `datastory.core.insights.InsightType` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت_يكستراكتور` | `datastory.core.insights.InsightExtractor` | دالة |
| `داتاستوري_كور_ينسيغتس_ينسيغت_يكستراكتور_يكستراكت` | `datastory.core.insights.InsightExtractor.extract` | دالة |
| `داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير` | `datastory.loaders.data_loader.DataLoader` | دالة |
| `داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير_جلب_سوبورتيد_فورماتس` | `datastory.loaders.data_loader.DataLoader.get_supported_formats` | دالة |
| `داتاستوري_لوديرس_بيانات_لودير_بيانات_لودير_حمّل` | `datastory.loaders.data_loader.DataLoader.load` | دالة |
| `داتاستوري_نارات` | `datastory.narrate` | دالة |
| `داتاستوري_ناراتيون_جينيراتور_ناراتيف_جينيراتور` | `datastory.narration.generator.NarrativeGenerator` | دالة |
| `داتاستوري_ناراتيون_جينيراتور_ناراتيف_جينيراتور_جينيرات` | `datastory.narration.generator.NarrativeGenerator.generate` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_بلوراليز` | `datastory.utils.helpers.pluralize` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_ترونكات_نص` | `datastory.utils.helpers.truncate_text` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_ساف_ديفيد` | `datastory.utils.helpers.safe_divide` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_فورمات_بيرسينتاج` | `datastory.utils.helpers.format_percentage` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_فورمات_تاريخ` | `datastory.utils.helpers.format_date` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_فورمات_رقم` | `datastory.utils.helpers.format_number` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_كالكولات_بيرسينتاج_تشانج` | `datastory.utils.helpers.calculate_percentage_change` | دالة |
| `داتاستوري_وتيلس_هيلبيرس_كلين_كولومن_اسم` | `datastory.utils.helpers.clean_column_name` | دالة |
