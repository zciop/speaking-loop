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

EXTRA={
 "ko":("이거 얼마예요?","역까지 얼마나 걸려요?","천천히 말씀해 주세요.","다시 설명해 주세요."),
 "en":("How much is this?","How long does it take to get to the station?","Could you speak more slowly?","Could you explain that again?"),
 "ja":("これはいくらですか。","駅までどのくらいかかりますか。","もう少しゆっくり話してください。","もう一度説明してください。"),
 "zh-Hans":("这个多少钱？","到车站要多久？","请说慢一点。","请再解释一下。"),
 "zh-Hant":("這個多少錢？","到車站要多久？","請說慢一點。","請再解釋一下。"),
 "es":("¿Cuánto cuesta esto?","¿Cuánto se tarda en llegar a la estación?","¿Puede hablar más despacio?","¿Puede explicarlo otra vez?"),
 "fr":("Combien ça coûte ?","Combien de temps faut-il pour aller à la gare ?","Pourriez-vous parler plus lentement ?","Pourriez-vous expliquer cela encore une fois ?"),
 "de":("Wie viel kostet das?","Wie lange dauert es bis zum Bahnhof?","Könnten Sie langsamer sprechen?","Könnten Sie das noch einmal erklären?"),
 "vi":("Cái này giá bao nhiêu?","Đến ga mất bao lâu?","Bạn có thể nói chậm hơn không?","Bạn có thể giải thích lại không?"),
 "th":("อันนี้ราคาเท่าไหร่","ไปสถานีใช้เวลานานเท่าไหร่","ช่วยพูดช้าลงหน่อยได้ไหม","ช่วยอธิบายอีกครั้งได้ไหม"),
}
SKILL_CONTEXTS={"polite_request":("restaurant","hotel"),"information_question":("shop","transport"),"clarification":("daily","classroom")}
def lesson(target, context):
    if target not in LESSONS:
        raise ValueError("Unsupported lesson")
    if context in SKILL_CONTEXTS["polite_request"]:
        entry=LESSONS[target]
        return {"target":target,"context":context,"skill":entry["skill"],"example":entry[context],"focus":entry["focus"]}
    contexts=("shop","transport","daily","classroom")
    if context not in contexts:
        raise ValueError("Unsupported lesson")
    i=contexts.index(context)
    skill="information_question" if i<2 else "clarification"
    return {"target":target,"context":context,"skill":skill,"example":EXTRA[target][i],"focus":skill}
