"""Curated starter examples, not a complete curriculum."""
LESSONS = {
 "ko": {"skill":"polite_request","restaurant":"물 좀 주세요.","hotel":"수건 좀 주세요.","focus":"polite request"},
 "en": {"skill":"polite_request","restaurant":"Could I have some water?","hotel":"Could I have another towel?","focus":"polite modal request"},
 "ja": {"skill":"polite_request","restaurant":"お水をください。","hotel":"タオルをください。","focus":"object particle and polite request"},
 "zh-Hans": {"skill":"polite_request","restaurant":"请给我一杯水。","hotel":"请给我一条毛巾。","focus":"polite request and measure words"},
 "zh-Hant": {"skill":"polite_request","restaurant":"請給我一杯水。","hotel":"請給我一條毛巾。","focus":"polite request and measure words"},
}

def lesson(target, context):
    if target not in LESSONS or context not in ("restaurant","hotel"):
        raise ValueError("Unsupported lesson")
    entry = LESSONS[target]
    return {"target":target,"context":context,"skill":entry["skill"],
            "example":entry[context],"focus":entry["focus"]}
