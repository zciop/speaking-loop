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
THIRD={"ko":["물 한 잔 주세요.","수건을 더 받을 수 있을까요?","이건 얼마예요?","막차는 몇 시예요?","다시 말해 주세요.","조금 더 천천히 설명해 주세요."],"en":["Could I have a glass of water?","Could I have an extra towel?","How much does this cost?","When is the last train?","Could you say that again?","Could you explain that more slowly?"],"ja":["お水を一杯いただけますか。","タオルをもう一枚いただけますか。","これはいくらですか。","終電は何時ですか。","もう一度言ってください。","もう少しゆっくり説明してください。"],"zh-Hans":["请给我一杯水。","可以再给我一条毛巾吗？","这个多少钱？","末班车几点？","请再说一遍。","请讲慢一点。"],"zh-Hant":["請給我一杯水。","可以再給我一條毛巾嗎？","這個多少錢？","末班車幾點？","請再說一遍。","請講慢一點。"],"es":["¿Me trae un vaso de agua?","¿Me puede dar otra toalla?","¿Cuánto cuesta esto?","¿A qué hora sale el último tren?","¿Puede repetirlo?","¿Puede explicarlo más despacio?"],"fr":["Pourrais-je avoir un verre d’eau ?","Pourrais-je avoir une serviette supplémentaire ?","Combien ça coûte ?","À quelle heure part le dernier train ?","Pourriez-vous répéter ?","Pourriez-vous expliquer plus lentement ?"],"de":["Könnte ich ein Glas Wasser bekommen?","Könnte ich ein zusätzliches Handtuch bekommen?","Wie viel kostet das?","Wann fährt der letzte Zug?","Könnten Sie das wiederholen?","Könnten Sie das langsamer erklären?"],"vi":["Cho tôi một ly nước được không?","Cho tôi thêm một chiếc khăn được không?","Cái này giá bao nhiêu?","Chuyến tàu cuối cùng lúc mấy giờ?","Bạn có thể nói lại không?","Bạn có thể giải thích chậm hơn không?"],"th":["ขอน้ำหนึ่งแก้วได้ไหม","ขอผ้าเช็ดตัวเพิ่มได้ไหม","อันนี้ราคาเท่าไหร่","รถไฟเที่ยวสุดท้ายกี่โมง","ช่วยพูดอีกครั้งได้ไหม","ช่วยอธิบายช้าลงหน่อยได้ไหม"]}
def practice_bank(target,context):
    base=lesson(target,context)
    return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":context+"-01","text":base["example"]},{"id":context+"-02","text":ALTERNATES[target][CONTEXTS.index(context)]},{"id":context+"-03","text":THIRD[target][CONTEXTS.index(context)]}],"scope":"starter_examples_pending_native_review"}
