"""مولّد تلقائياً — مكتبة chardet لـ APL.

كشف ترميز النص.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chardet، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHARDET_FUNCS = {
    "شاردت_اوتبوت_ناميس_ابلي_بريفيريد_سوبيرسيت": "chardet.output_names.apply_preferred_superset",
    "شاردت_اوتبوت_ناميس_ابلي_كومبات_ناميس": "chardet.output_names.apply_compat_names",
    "شاردت_بيبيلين_اسي_ديتيكت_اسي": "chardet.pipeline.ascii.detect_ascii",
    "شاردت_بيبيلين_بوستبروسيس_بوستبروسيس_ريسولتس": "chardet.pipeline.postprocess.postprocess_results",
    "شاردت_بيبيلين_بوستبروسيس_سكورينج_فلور": "chardet.pipeline.postprocess.scoring_floor",
    "شاردت_بيبيلين_بوستبروسيس_فورسيد_ينكودينجس": "chardet.pipeline.postprocess.forced_encodings",
    "شاردت_بيبيلين_بوم_ديتيكت_بوم": "chardet.pipeline.bom.detect_bom",
    "شاردت_بيبيلين_بيبيلين_كونتيكست": "chardet.pipeline.PipelineContext",
    "شاردت_بيبيلين_بيناري_هل_بيناري": "chardet.pipeline.binary.is_binary",
    "شاردت_بيبيلين_ديتيكتيون_قاموس": "chardet.pipeline.DetectionDict",
    "شاردت_بيبيلين_ديتيكتيون_نتيجة": "chardet.pipeline.DetectionResult",
    "شاردت_بيبيلين_ديتيكتيون_نتيجة_إلى_قاموس": "chardet.pipeline.DetectionResult.to_dict",
    "شاردت_بيبيلين_ستاتيستيكال_سكور_كانديداتيس": "chardet.pipeline.statistical.score_candidates",
    "شاردت_بيبيلين_ستروكتورال_كومبوت_ستروكتورال_سكور": "chardet.pipeline.structural.compute_structural_score",
    "شاردت_بيبيلين_ستروكتورال_كومبوت_ليد_بيت_ديفيرسيتي": "chardet.pipeline.structural.compute_lead_byte_diversity",
    "شاردت_بيبيلين_ستروكتورال_كومبوت_مولتيبيت_بيت_كوفيراج": "chardet.pipeline.structural.compute_multibyte_byte_coverage",
    "شاردت_بيبيلين_فاليديتي_صفّي_حسب_فاليديتي": "chardet.pipeline.validity.filter_by_validity",
    "شاردت_بيبيلين_كونفوسيون_اربيترات_ديستينجويشينج_بايتات": "chardet.pipeline.confusion.arbitrate_distinguishing_bytes",
    "شاردت_بيبيلين_كونفوسيون_بويلد_فوكوسيد_بروفيل": "chardet.pipeline.confusion.build_focused_profile",
    "شاردت_بيبيلين_كونفوسيون_ديسيرياليز_كونفوسيون_بيانات_فروم_بايتات": "chardet.pipeline.confusion.deserialize_confusion_data_from_bytes",
    "شاردت_بيبيلين_كونفوسيون_ريسولف_حسب_بيجرام_ريسكور": "chardet.pipeline.confusion.resolve_by_bigram_rescore",
    "شاردت_بيبيلين_كونفوسيون_ريسولف_حسب_كاتيجوري_فوتينج": "chardet.pipeline.confusion.resolve_by_category_voting",
    "شاردت_بيبيلين_كونفوسيون_ريسولف_كونفوسيون_جراوبس": "chardet.pipeline.confusion.resolve_confusion_groups",
    "شاردت_بيبيلين_كونفوسيون_كونفوسيون_زوج_وينير": "chardet.pipeline.confusion.confusion_pair_winner",
    "شاردت_بيبيلين_لانجواج_فيل_لانجواجيس": "chardet.pipeline.language.fill_languages",
    "شاردت_بيبيلين_ماجيك_ديتيكت_ماجيك": "chardet.pipeline.magic.detect_magic",
    "شاردت_بيبيلين_ماركوب_بروموت_ماركوب_سوبيرسيت": "chardet.pipeline.markup.promote_markup_superset",
    "شاردت_بيبيلين_ماركوب_ديتيكت_ماركوب_تشارسيت": "chardet.pipeline.markup.detect_markup_charset",
    "شاردت_بيبيلين_وتف_1632_ديتيكت_وتف_1632_باتيرنس": "chardet.pipeline.utf1632.detect_utf1632_patterns",
    "شاردت_بيبيلين_وتف_8_ديتيكت_وتف_8": "chardet.pipeline.utf8.detect_utf8",
    "شاردت_بيبيلين_وتف_8_سكان_وتف_8": "chardet.pipeline.utf8.scan_utf8",
    "شاردت_بيبيلين_ورتشيستراتور_شغّل_بيبيلين": "chardet.pipeline.orchestrator.run_pipeline",
    "شاردت_بيبيلين_يسكاب_ديتيكت_يسكاب_ينكودينج": "chardet.pipeline.escape.detect_escape_encoding",
    "شاردت_ديتيكت": "chardet.detect",
    "شاردت_ديتيكت_كل": "chardet.detect_all",
    "شاردت_ديتيكتور_ونيفيرسال_ديتيكتور": "chardet.detector.UniversalDetector",
    "شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_أغلق": "chardet.detector.UniversalDetector.close",
    "شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_ريسيت": "chardet.detector.UniversalDetector.reset",
    "شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_فيد": "chardet.detector.UniversalDetector.feed",
    "شاردت_ريجيستري_نورماليز_ينكودينجس": "chardet.registry.normalize_encodings",
    "شاردت_ريجيستري_ينكودينج_معلومات": "chardet.registry.EncodingInfo",
    "شاردت_كلي_مين": "chardet.cli.main",
    "شاردت_موديلس_بيجرام_بروفيل": "chardet.models.BigramProfile",
    "شاردت_موديلس_بيجرام_بروفيل_فروم_ويغتيد_فريق": "chardet.models.BigramProfile.from_weighted_freq",
    "شاردت_موديلس_بيجرام_بروفيل_فور_لانجواج": "chardet.models.BigramProfile.for_language",
    "شاردت_موديلس_حمّل_موديلس": "chardet.models.load_models",
    "شاردت_موديلس_سكور_بيست_لانجواج": "chardet.models.score_best_language",
    "شاردت_موديلس_سكور_ويث_بروفيل": "chardet.models.score_with_profile",
    "شاردت_موديلس_يملك_موديل_فاريانتس": "chardet.models.has_model_variants",
    "شاردت_موديلس_ينفير_لانجواج": "chardet.models.infer_language",
    "شاردت_يفالواتيون_هل_اكسيبتابل": "chardet.evaluation.is_acceptable",
    "شاردت_يفالواتيون_هل_كوريكت": "chardet.evaluation.is_correct",
    "شاردت_يفالواتيون_هل_لانجواج_يكويفالينت": "chardet.evaluation.is_language_equivalent",
    "شاردت_يفالواتيون_هل_يكساكت_طابق": "chardet.evaluation.is_exact_match",
    "شاردت_يفالواتيون_هل_يكويفالينت_ديتيكتيون": "chardet.evaluation.is_equivalent_detection",
    "شاردت_ينومس_لانجواج_صفّي": "chardet.enums.LanguageFilter",
    "شاردت_ينومس_ينكودينج_يرا": "chardet.enums.EncodingEra",
}

CHARDET_CONSTS = {
    "شاردت_افتراضي_MAX_BYTES": "chardet.DEFAULT_MAX_BYTES",
    "شاردت_بيبيلين_ASCII_TEXT_BYTES": "chardet.pipeline.ASCII_TEXT_BYTES",
    "شاردت_بيبيلين_HIGH_BYTES": "chardet.pipeline.HIGH_BYTES",
    "شاردت_بيبيلين_اسي_ASCII_TEXT_BYTES": "chardet.pipeline.ascii.ASCII_TEXT_BYTES",
    "شاردت_بيبيلين_بوستبروسيس_ART_لانجواج": "chardet.pipeline.postprocess.ART_LANGUAGE",
    "شاردت_بيبيلين_بوستبروسيس_صارم_TIER_MAX_CONF": "chardet.pipeline.postprocess.STRICT_TIER_MAX_CONF",
    "شاردت_بيبيلين_بوستبروسيس_كونفوسيون_BAND": "chardet.pipeline.postprocess.CONFUSION_BAND",
    "شاردت_بيبيلين_بوستبروسيس_كونفوسيون_FLOOR_RATIO": "chardet.pipeline.postprocess.CONFUSION_FLOOR_RATIO",
    "شاردت_بيبيلين_بيناري_افتراضي_MAX_BYTES": "chardet.pipeline.binary.DEFAULT_MAX_BYTES",
    "شاردت_بيبيلين_ديتيرمينيستيك_كونفيدينك": "chardet.pipeline.DETERMINISTIC_CONFIDENCE",
    "شاردت_بيبيلين_ستروكتورال_HIGH_BYTES": "chardet.pipeline.structural.HIGH_BYTES",
    "شاردت_بيبيلين_كونفوسيون_ART_لانجواج": "chardet.pipeline.confusion.ART_LANGUAGE",
    "شاردت_بيبيلين_كونفوسيون_صارم_TIER_MAX_CONF": "chardet.pipeline.confusion.STRICT_TIER_MAX_CONF",
    "شاردت_بيبيلين_كونفوسيون_كونفوسيون_BAND": "chardet.pipeline.confusion.CONFUSION_BAND",
    "شاردت_بيبيلين_كونفوسيون_كونفوسيون_FLOOR_RATIO": "chardet.pipeline.confusion.CONFUSION_FLOOR_RATIO",
    "شاردت_بيبيلين_ماركوب_ديتيرمينيستيك_كونفيدينك": "chardet.pipeline.markup.DETERMINISTIC_CONFIDENCE",
    "شاردت_بيبيلين_وتف_1632_ASCII_TEXT_BYTES": "chardet.pipeline.utf1632.ASCII_TEXT_BYTES",
    "شاردت_بيبيلين_وتف_1632_ديتيرمينيستيك_كونفيدينك": "chardet.pipeline.utf1632.DETERMINISTIC_CONFIDENCE",
    "شاردت_بيبيلين_ورتشيستراتور_HIGH_BYTES": "chardet.pipeline.orchestrator.HIGH_BYTES",
    "شاردت_بيبيلين_ورتشيستراتور_افتراضي_MAX_BYTES": "chardet.pipeline.orchestrator.DEFAULT_MAX_BYTES",
    "شاردت_بيبيلين_ورتشيستراتور_ديتيرمينيستيك_كونفيدينك": "chardet.pipeline.orchestrator.DETERMINISTIC_CONFIDENCE",
    "شاردت_بيبيلين_ورتشيستراتور_يفيدينك_CAP_BYTES": "chardet.pipeline.orchestrator.EVIDENCE_CAP_BYTES",
    "شاردت_بيبيلين_يسكاب_ديتيرمينيستيك_كونفيدينك": "chardet.pipeline.escape.DETERMINISTIC_CONFIDENCE",
    "شاردت_بيبيلين_يسكاب_يفيدينك_CAP_BYTES": "chardet.pipeline.escape.EVIDENCE_CAP_BYTES",
    "شاردت_ديتيكتور_افتراضي_MAX_BYTES": "chardet.detector.DEFAULT_MAX_BYTES",
    "شاردت_ديتيكتور_ونيفيرسال_ديتيكتور_مينيموم_ثريشولد": "chardet.detector.UniversalDetector.MINIMUM_THRESHOLD",
    "شاردت_كلي_افتراضي_MAX_BYTES": "chardet.cli.DEFAULT_MAX_BYTES",
    "شاردت_موديلس_ART_لانجواج": "chardet.models.ART_LANGUAGE",
    "شاردت_مينيموم_ثريشولد": "chardet.MINIMUM_THRESHOLD",
    "شاردت_ينومس_لانجواج_صفّي_ALL": "chardet.enums.LanguageFilter.ALL",
    "شاردت_ينومس_لانجواج_صفّي_CJK": "chardet.enums.LanguageFilter.CJK",
    "شاردت_ينومس_لانجواج_صفّي_NON_CJK": "chardet.enums.LanguageFilter.NON_CJK",
    "شاردت_ينومس_لانجواج_صفّي_تشينيس": "chardet.enums.LanguageFilter.CHINESE",
    "شاردت_ينومس_لانجواج_صفّي_تشينيس_تراديتيونال": "chardet.enums.LanguageFilter.CHINESE_TRADITIONAL",
    "شاردت_ينومس_لانجواج_صفّي_تشينيس_سيمبليفيد": "chardet.enums.LanguageFilter.CHINESE_SIMPLIFIED",
    "شاردت_ينومس_لانجواج_صفّي_جابانيس": "chardet.enums.LanguageFilter.JAPANESE",
    "شاردت_ينومس_لانجواج_صفّي_كورين": "chardet.enums.LanguageFilter.KOREAN",
    "شاردت_ينومس_ينكودينج_يرا_ALL": "chardet.enums.EncodingEra.ALL",
    "شاردت_ينومس_ينكودينج_يرا_DOS": "chardet.enums.EncodingEra.DOS",
    "شاردت_ينومس_ينكودينج_يرا_ليجاسي_ISO": "chardet.enums.EncodingEra.LEGACY_ISO",
    "شاردت_ينومس_ينكودينج_يرا_ليجاسي_MAC": "chardet.enums.EncodingEra.LEGACY_MAC",
    "شاردت_ينومس_ينكودينج_يرا_ليجاسي_ريجيونال": "chardet.enums.EncodingEra.LEGACY_REGIONAL",
    "شاردت_ينومس_ينكودينج_يرا_موديرن_WEB": "chardet.enums.EncodingEra.MODERN_WEB",
    "شاردت_ينومس_ينكودينج_يرا_مينفرام": "chardet.enums.EncodingEra.MAINFRAME",
}

IMPORT_MODULES = ['chardet', 'chardet.cli', 'chardet.detector', 'chardet.enums', 'chardet.evaluation', 'chardet.models', 'chardet.output_names', 'chardet.pipeline', 'chardet.pipeline.ascii', 'chardet.pipeline.binary', 'chardet.pipeline.bom', 'chardet.pipeline.confusion', 'chardet.pipeline.escape', 'chardet.pipeline.language', 'chardet.pipeline.magic', 'chardet.pipeline.markup', 'chardet.pipeline.orchestrator', 'chardet.pipeline.postprocess', 'chardet.pipeline.statistical', 'chardet.pipeline.structural', 'chardet.pipeline.utf1632', 'chardet.pipeline.utf8', 'chardet.pipeline.validity', 'chardet.registry']
IMPORT_CHECK = r"(?<![\w.])(?:chardet)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHARDET_HELP = [
    "# chardet - كشف ترميز النص",
]

_CHARDET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chardet_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHARDET_CONSTS:
        return CHARDET_CONSTS[word]
    if word in CHARDET_FUNCS:
        return CHARDET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHARDET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHARDET_TOKEN.sub(_chardet_replace, text)
