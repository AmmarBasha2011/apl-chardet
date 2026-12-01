# مكتبة chardet للغة APL

كشف ترميز النص. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chardet`.

## التثبيت

```
عمار مكتبة تحميل chardet
```

أو من داخل مشروعك:

```apl
استورد chardet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chardet`، فلازم تكون متسطبة:

```
pip install chardet
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 57، الثوابت: 44).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `شاردت_اوتبوت_ناميس_ابلي_بريفيريد_سوبيرسيت` | `chardet.output_names.apply_preferred_superset` | دالة |
| `شاردت_اوتبوت_ناميس_ابلي_كومبات_ناميس` | `chardet.output_names.apply_compat_names` | دالة |
| `شاردت_بيبيلين_اسي_ديتيكت_اسي` | `chardet.pipeline.ascii.detect_ascii` | دالة |
| `شاردت_بيبيلين_بوستبروسيس_بوستبروسيس_ريسولتس` | `chardet.pipeline.postprocess.postprocess_results` | دالة |
| `شاردت_بيبيلين_بوستبروسيس_سكورينج_فلور` | `chardet.pipeline.postprocess.scoring_floor` | دالة |
| `شاردت_بيبيلين_بوستبروسيس_فورسيد_ينكودينجس` | `chardet.pipeline.postprocess.forced_encodings` | دالة |
| `شاردت_بيبيلين_بوم_ديتيكت_بوم` | `chardet.pipeline.bom.detect_bom` | دالة |
| `شاردت_بيبيلين_بيبيلين_كونتيكست` | `chardet.pipeline.PipelineContext` | دالة |
| `شاردت_بيبيلين_بيناري_هل_بيناري` | `chardet.pipeline.binary.is_binary` | دالة |
| `شاردت_بيبيلين_ديتيكتيون_قاموس` | `chardet.pipeline.DetectionDict` | دالة |
| `شاردت_بيبيلين_ديتيكتيون_نتيجة` | `chardet.pipeline.DetectionResult` | دالة |
| `شاردت_بيبيلين_ديتيكتيون_نتيجة_إلى_قاموس` | `chardet.pipeline.DetectionResult.to_dict` | دالة |
| `شاردت_بيبيلين_ستاتيستيكال_سكور_كانديداتيس` | `chardet.pipeline.statistical.score_candidates` | دالة |
| `شاردت_بيبيلين_ستروكتورال_كومبوت_ستروكتورال_سكور` | `chardet.pipeline.structural.compute_structural_score` | دالة |
| `شاردت_بيبيلين_ستروكتورال_كومبوت_ليد_بيت_ديفيرسيتي` | `chardet.pipeline.structural.compute_lead_byte_diversity` | دالة |
| `شاردت_بيبيلين_ستروكتورال_كومبوت_مولتيبيت_بيت_كوفيراج` | `chardet.pipeline.structural.compute_multibyte_byte_coverage` | دالة |
| `شاردت_بيبيلين_فاليديتي_صفّي_حسب_فاليديتي` | `chardet.pipeline.validity.filter_by_validity` | دالة |
| `شاردت_بيبيلين_كونفوسيون_اربيترات_ديستينجويشينج_بايتات` | `chardet.pipeline.confusion.arbitrate_distinguishing_bytes` | دالة |
| `شاردت_بيبيلين_كونفوسيون_بويلد_فوكوسيد_بروفيل` | `chardet.pipeline.confusion.build_focused_profile` | دالة |
| `شاردت_بيبيلين_كونفوسيون_ديسيرياليز_كونفوسيون_بيانات_فروم_بايتات` | `chardet.pipeline.confusion.deserialize_confusion_data_from_bytes` | دالة |
| `شاردت_بيبيلين_كونفوسيون_ريسولف_حسب_بيجرام_ريسكور` | `chardet.pipeline.confusion.resolve_by_bigram_rescore` | دالة |
| `شاردت_بيبيلين_كونفوسيون_ريسولف_حسب_كاتيجوري_فوتينج` | `chardet.pipeline.confusion.resolve_by_category_voting` | دالة |
| `شاردت_بيبيلين_كونفوسيون_ريسولف_كونفوسيون_جراوبس` | `chardet.pipeline.confusion.resolve_confusion_groups` | دالة |
| `شاردت_بيبيلين_كونفوسيون_كونفوسيون_زوج_وينير` | `chardet.pipeline.confusion.confusion_pair_winner` | دالة |
| `شاردت_بيبيلين_لانجواج_فيل_لانجواجيس` | `chardet.pipeline.language.fill_languages` | دالة |
| `شاردت_بيبيلين_ماجيك_ديتيكت_ماجيك` | `chardet.pipeline.magic.detect_magic` | دالة |
| `شاردت_بيبيلين_ماركوب_بروموت_ماركوب_سوبيرسيت` | `chardet.pipeline.markup.promote_markup_superset` | دالة |
| `شاردت_بيبيلين_ماركوب_ديتيكت_ماركوب_تشارسيت` | `chardet.pipeline.markup.detect_markup_charset` | دالة |
| `شاردت_بيبيلين_وتف_1632_ديتيكت_وتف_1632_باتيرنس` | `chardet.pipeline.utf1632.detect_utf1632_patterns` | دالة |
| `شاردت_بيبيلين_وتف_8_ديتيكت_وتف_8` | `chardet.pipeline.utf8.detect_utf8` | دالة |
| `شاردت_بيبيلين_وتف_8_سكان_وتف_8` | `chardet.pipeline.utf8.scan_utf8` | دالة |
| `شاردت_بيبيلين_ورتشيستراتور_شغّل_بيبيلين` | `chardet.pipeline.orchestrator.run_pipeline` | دالة |
| `شاردت_بيبيلين_يسكاب_ديتيكت_يسكاب_ينكودينج` | `chardet.pipeline.escape.detect_escape_encoding` | دالة |
| `شاردت_ديتيكت` | `chardet.detect` | دالة |
| `شاردت_ديتيكت_كل` | `chardet.detect_all` | دالة |
| `شاردت_ديتيكتور_ونيفيرسال_ديتيكتور` | `chardet.detector.UniversalDetector` | دالة |
| `شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_أغلق` | `chardet.detector.UniversalDetector.close` | دالة |
| `شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_ريسيت` | `chardet.detector.UniversalDetector.reset` | دالة |
| `شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_فيد` | `chardet.detector.UniversalDetector.feed` | دالة |
| `شاردت_ريجيستري_نورماليز_ينكودينجس` | `chardet.registry.normalize_encodings` | دالة |
| `شاردت_ريجيستري_ينكودينج_معلومات` | `chardet.registry.EncodingInfo` | دالة |
| `شاردت_كلي_مين` | `chardet.cli.main` | دالة |
| `شاردت_موديلس_بيجرام_بروفيل` | `chardet.models.BigramProfile` | دالة |
| `شاردت_موديلس_بيجرام_بروفيل_فروم_ويغتيد_فريق` | `chardet.models.BigramProfile.from_weighted_freq` | دالة |
| `شاردت_موديلس_بيجرام_بروفيل_فور_لانجواج` | `chardet.models.BigramProfile.for_language` | دالة |
| `شاردت_موديلس_حمّل_موديلس` | `chardet.models.load_models` | دالة |
| `شاردت_موديلس_سكور_بيست_لانجواج` | `chardet.models.score_best_language` | دالة |
| `شاردت_موديلس_سكور_ويث_بروفيل` | `chardet.models.score_with_profile` | دالة |
| `شاردت_موديلس_يملك_موديل_فاريانتس` | `chardet.models.has_model_variants` | دالة |
| `شاردت_موديلس_ينفير_لانجواج` | `chardet.models.infer_language` | دالة |
| `شاردت_يفالواتيون_هل_اكسيبتابل` | `chardet.evaluation.is_acceptable` | دالة |
| `شاردت_يفالواتيون_هل_كوريكت` | `chardet.evaluation.is_correct` | دالة |
| `شاردت_يفالواتيون_هل_لانجواج_يكويفالينت` | `chardet.evaluation.is_language_equivalent` | دالة |
| `شاردت_يفالواتيون_هل_يكساكت_طابق` | `chardet.evaluation.is_exact_match` | دالة |
| `شاردت_يفالواتيون_هل_يكويفالينت_ديتيكتيون` | `chardet.evaluation.is_equivalent_detection` | دالة |
| `شاردت_ينومس_لانجواج_صفّي` | `chardet.enums.LanguageFilter` | دالة |
| `شاردت_ينومس_ينكودينج_يرا` | `chardet.enums.EncodingEra` | دالة |
| `شاردت_افتراضي_MAX_BYTES` | `chardet.DEFAULT_MAX_BYTES` | ثابت |
| `شاردت_بيبيلين_ASCII_TEXT_BYTES` | `chardet.pipeline.ASCII_TEXT_BYTES` | ثابت |
| `شاردت_بيبيلين_HIGH_BYTES` | `chardet.pipeline.HIGH_BYTES` | ثابت |
| `شاردت_بيبيلين_اسي_ASCII_TEXT_BYTES` | `chardet.pipeline.ascii.ASCII_TEXT_BYTES` | ثابت |
| `شاردت_بيبيلين_بوستبروسيس_ART_لانجواج` | `chardet.pipeline.postprocess.ART_LANGUAGE` | ثابت |
| `شاردت_بيبيلين_بوستبروسيس_صارم_TIER_MAX_CONF` | `chardet.pipeline.postprocess.STRICT_TIER_MAX_CONF` | ثابت |
| `شاردت_بيبيلين_بوستبروسيس_كونفوسيون_BAND` | `chardet.pipeline.postprocess.CONFUSION_BAND` | ثابت |
| `شاردت_بيبيلين_بوستبروسيس_كونفوسيون_FLOOR_RATIO` | `chardet.pipeline.postprocess.CONFUSION_FLOOR_RATIO` | ثابت |
| `شاردت_بيبيلين_بيناري_افتراضي_MAX_BYTES` | `chardet.pipeline.binary.DEFAULT_MAX_BYTES` | ثابت |
| `شاردت_بيبيلين_ديتيرمينيستيك_كونفيدينك` | `chardet.pipeline.DETERMINISTIC_CONFIDENCE` | ثابت |
| `شاردت_بيبيلين_ستروكتورال_HIGH_BYTES` | `chardet.pipeline.structural.HIGH_BYTES` | ثابت |
| `شاردت_بيبيلين_كونفوسيون_ART_لانجواج` | `chardet.pipeline.confusion.ART_LANGUAGE` | ثابت |
| `شاردت_بيبيلين_كونفوسيون_صارم_TIER_MAX_CONF` | `chardet.pipeline.confusion.STRICT_TIER_MAX_CONF` | ثابت |
| `شاردت_بيبيلين_كونفوسيون_كونفوسيون_BAND` | `chardet.pipeline.confusion.CONFUSION_BAND` | ثابت |
| `شاردت_بيبيلين_كونفوسيون_كونفوسيون_FLOOR_RATIO` | `chardet.pipeline.confusion.CONFUSION_FLOOR_RATIO` | ثابت |
| `شاردت_بيبيلين_ماركوب_ديتيرمينيستيك_كونفيدينك` | `chardet.pipeline.markup.DETERMINISTIC_CONFIDENCE` | ثابت |
| `شاردت_بيبيلين_وتف_1632_ASCII_TEXT_BYTES` | `chardet.pipeline.utf1632.ASCII_TEXT_BYTES` | ثابت |
| `شاردت_بيبيلين_وتف_1632_ديتيرمينيستيك_كونفيدينك` | `chardet.pipeline.utf1632.DETERMINISTIC_CONFIDENCE` | ثابت |
| `شاردت_بيبيلين_ورتشيستراتور_HIGH_BYTES` | `chardet.pipeline.orchestrator.HIGH_BYTES` | ثابت |
| `شاردت_بيبيلين_ورتشيستراتور_افتراضي_MAX_BYTES` | `chardet.pipeline.orchestrator.DEFAULT_MAX_BYTES` | ثابت |
| `شاردت_بيبيلين_ورتشيستراتور_ديتيرمينيستيك_كونفيدينك` | `chardet.pipeline.orchestrator.DETERMINISTIC_CONFIDENCE` | ثابت |
| `شاردت_بيبيلين_ورتشيستراتور_يفيدينك_CAP_BYTES` | `chardet.pipeline.orchestrator.EVIDENCE_CAP_BYTES` | ثابت |
| `شاردت_بيبيلين_يسكاب_ديتيرمينيستيك_كونفيدينك` | `chardet.pipeline.escape.DETERMINISTIC_CONFIDENCE` | ثابت |
| `شاردت_بيبيلين_يسكاب_يفيدينك_CAP_BYTES` | `chardet.pipeline.escape.EVIDENCE_CAP_BYTES` | ثابت |
| `شاردت_ديتيكتور_افتراضي_MAX_BYTES` | `chardet.detector.DEFAULT_MAX_BYTES` | ثابت |
| `شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_مينيموم_ثريشولد` | `chardet.detector.UniversalDetector.MINIMUM_THRESHOLD` | ثابت |
| `شاردت_كلي_افتراضي_MAX_BYTES` | `chardet.cli.DEFAULT_MAX_BYTES` | ثابت |
| `شاردت_موديلس_ART_لانجواج` | `chardet.models.ART_LANGUAGE` | ثابت |
| `شاردت_مينيموم_ثريشولد` | `chardet.MINIMUM_THRESHOLD` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_ALL` | `chardet.enums.LanguageFilter.ALL` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_CJK` | `chardet.enums.LanguageFilter.CJK` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_NON_CJK` | `chardet.enums.LanguageFilter.NON_CJK` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_تشينيس` | `chardet.enums.LanguageFilter.CHINESE` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_تشينيس_تراديتيونال` | `chardet.enums.LanguageFilter.CHINESE_TRADITIONAL` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_تشينيس_سيمبليفيد` | `chardet.enums.LanguageFilter.CHINESE_SIMPLIFIED` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_جابانيس` | `chardet.enums.LanguageFilter.JAPANESE` | ثابت |
| `شاردت_ينومس_لانجواج_صفّي_كورين` | `chardet.enums.LanguageFilter.KOREAN` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_ALL` | `chardet.enums.EncodingEra.ALL` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_DOS` | `chardet.enums.EncodingEra.DOS` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_ليجاسي_ISO` | `chardet.enums.EncodingEra.LEGACY_ISO` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_ليجاسي_MAC` | `chardet.enums.EncodingEra.LEGACY_MAC` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_ليجاسي_ريجيونال` | `chardet.enums.EncodingEra.LEGACY_REGIONAL` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_موديرن_WEB` | `chardet.enums.EncodingEra.MODERN_WEB` | ثابت |
| `شاردت_ينومس_ينكودينج_يرا_مينفرام` | `chardet.enums.EncodingEra.MAINFRAME` | ثابت |
