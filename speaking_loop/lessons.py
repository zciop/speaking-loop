"""Curated starter examples, not a complete curriculum."""
LESSONS = {
 "vi": {"skill":"polite_request","restaurant":"Cho tôi xin một ly nước.","hotel":"Cho tôi xin thêm một chiếc khăn tắm.","focus":"polite request"},
 "th": {"skill":"polite_request","restaurant":"ขอน้ำหนึ่งแก้วได้ไหม","hotel":"ขอผ้าเช็ดตัวเพิ่มได้ไหม","focus":"request and context-dependent polite particles"},
 "es": {"skill":"polite_request","restaurant":"¿Me puede traer un vaso de agua, por favor?","hotel":"¿Me puede traer otra toalla, por favor?","focus":"polite request with poder"},
 "fr": {"skill":"polite_request","restaurant":"Pourriez-vous m’apporter un verre d’eau, s’il vous plaît ?","hotel":"Pourriez-vous m’apporter une autre serviette, s’il vous plaît ?","focus":"conditional and polite address"},
 "de": {"skill":"polite_request","restaurant":"Könnten Sie mir bitte ein Glas Wasser bringen?","hotel":"Könnten Sie mir bitte noch ein Handtuch bringen?","focus":"polite modal and dative"},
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
