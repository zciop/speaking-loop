from speaking_loop.lessons import lesson,SKILL_CONTEXTS
CONTEXTS=("restaurant","hotel","shop","transport","daily","classroom")
ALTERNATES={
  "ko": [
    "메뉴를 보여 주세요.",
    "조용한 방으로 바꿔 주세요.",
    "다른 색도 있나요?",
    "어디에서 갈아타요?",
    "무슨 뜻이에요?",
    "예를 들어 주세요."
  ],
  "en": [
    "Could I see the menu?",
    "Could I change to a quieter room?",
    "Do you have this in another color?",
    "Where do I need to change trains?",
    "What do you mean?",
    "Could you give me an example?"
  ],
  "ja": [
    "メニューを見せてください。",
    "静かな部屋に変えていただけますか。",
    "ほかの色はありますか。",
    "どこで乗り換えますか。",
    "どういう意味ですか。",
    "例を挙げてください。"
  ],
  "zh-Hans": [
    "请给我看看菜单。",
    "可以换一间安静一点的房间吗？",
    "有别的颜色吗？",
    "在哪里换乘？",
    "这是什么意思？",
    "请举个例子。"
  ],
  "zh-Hant": [
    "請給我看看菜單。",
    "可以換一間安靜一點的房間嗎？",
    "有別的顏色嗎？",
    "在哪裡轉乘？",
    "這是什麼意思？",
    "請舉個例子。"
  ],
  "es": [
    "¿Me puede mostrar el menú?",
    "¿Podría cambiarme a una habitación más tranquila?",
    "¿Lo tiene en otro color?",
    "¿Dónde tengo que hacer transbordo?",
    "¿Qué quiere decir?",
    "¿Puede darme un ejemplo?"
  ],
  "fr": [
    "Pourriez-vous me montrer le menu ?",
    "Pourrais-je avoir une chambre plus calme ?",
    "Vous l’avez dans une autre couleur ?",
    "Où dois-je changer de train ?",
    "Qu’est-ce que cela veut dire ?",
    "Pourriez-vous donner un exemple ?"
  ],
  "de": [
    "Könnten Sie mir die Speisekarte zeigen?",
    "Könnte ich ein ruhigeres Zimmer bekommen?",
    "Gibt es das in einer anderen Farbe?",
    "Wo muss ich umsteigen?",
    "Was bedeutet das?",
    "Könnten Sie ein Beispiel geben?"
  ],
  "vi": [
    "Cho tôi xem thực đơn được không?",
    "Tôi có thể đổi sang phòng yên tĩnh hơn không?",
    "Có màu khác không?",
    "Tôi phải đổi tàu ở đâu?",
    "Câu đó có nghĩa là gì?",
    "Bạn có thể cho một ví dụ không?"
  ],
  "th": [
    "ขอดูเมนูหน่อยได้ไหม",
    "ขอเปลี่ยนเป็นห้องที่เงียบกว่านี้ได้ไหม",
    "มีสีอื่นไหม",
    "ต้องเปลี่ยนรถไฟที่ไหน",
    "หมายความว่าอะไร",
    "ช่วยยกตัวอย่างหน่อยได้ไหม"
  ]
}
def practice_bank(target,context):
    base=lesson(target,context)
    return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":context+"-01","text":base["example"]},{"id":context+"-02","text":ALTERNATES[target][CONTEXTS.index(context)]}],"scope":"starter_examples_pending_native_review"}
