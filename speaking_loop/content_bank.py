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
THIRD={"ko":["얼음 없이 물을 주세요.","베개를 하나 더 주세요.","더 큰 사이즈가 있나요?","막차는 몇 시예요?","다시 말해 주세요.","조금 더 천천히 설명해 주세요."],"en":["Could I have water without ice?","Could I have an extra pillow?","Do you have a larger size?","When is the last train?","Could you say that again?","Could you explain that more slowly?"],"ja":["氷なしのお水をお願いします。","枕をもう一ついただけますか。","もっと大きいサイズはありますか。","終電は何時ですか。","もう一度言ってください。","もう少しゆっくり説明してください。"],"zh-Hans":["请给我不加冰的水。","可以再给我一个枕头吗？","有大一点的尺码吗？","末班车几点？","请再说一遍。","请讲慢一点。"],"zh-Hant":["請給我不加冰的水。","可以再給我一個枕頭嗎？","有大一點的尺寸嗎？","末班車幾點？","請再說一遍。","請講慢一點。"],"es":["¿Me trae agua sin hielo?","¿Me puede dar otra almohada?","¿Tiene una talla más grande?","¿A qué hora sale el último tren?","¿Puede repetirlo?","¿Puede explicarlo más despacio?"],"fr":["Pourrais-je avoir de l’eau sans glaçons ?","Pourrais-je avoir un oreiller supplémentaire ?","Avez-vous une taille plus grande ?","À quelle heure part le dernier train ?","Pourriez-vous répéter ?","Pourriez-vous expliquer plus lentement ?"],"de":["Könnte ich Wasser ohne Eis bekommen?","Könnte ich ein zusätzliches Kissen bekommen?","Gibt es eine größere Größe?","Wann fährt der letzte Zug?","Könnten Sie das wiederholen?","Könnten Sie das langsamer erklären?"],"vi":["Cho tôi nước không đá được không?","Cho tôi thêm một chiếc gối được không?","Có cỡ lớn hơn không?","Chuyến tàu cuối cùng lúc mấy giờ?","Bạn có thể nói lại không?","Bạn có thể giải thích chậm hơn không?"],"th":["ขอน้ำไม่ใส่น้ำแข็งได้ไหม","ขอหมอนเพิ่มได้ไหม","มีขนาดใหญ่กว่านี้ไหม","รถไฟเที่ยวสุดท้ายกี่โมง","ช่วยพูดอีกครั้งได้ไหม","ช่วยอธิบายช้าลงหน่อยได้ไหม"]}
FOURTH={"ko":["계산서 좀 주세요.","방 청소를 부탁드려요.","이 상품은 할인되나요?","이 버스는 시청에 가나요?","제가 제대로 이해했나요?","이 부분을 다시 설명해 주세요."],"en":["Could I have the bill?","Could you clean my room?","Is this item on sale?","Does this bus go to city hall?","Have I understood correctly?","Could you explain this part again?"],"ja":["お会計をお願いします。","部屋の掃除をお願いできますか。","これは割引になりますか。","このバスは市役所に行きますか。","この理解で合っていますか。","この部分をもう一度説明してください。"],"zh-Hans":["请买单。","可以打扫一下房间吗？","这件商品打折吗？","这辆公交车到市政府吗？","我理解得对吗？","请再解释一下这部分。"],"zh-Hant":["請結帳。","可以打掃一下房間嗎？","這件商品打折嗎？","這輛公車到市政府嗎？","我理解得對嗎？","請再解釋一下這部分。"],"es":["¿Me trae la cuenta?","¿Podrían limpiar mi habitación?","¿Este artículo tiene descuento?","¿Este autobús va al ayuntamiento?","¿Lo he entendido bien?","¿Puede explicar esta parte otra vez?"],"fr":["L’addition, s’il vous plaît.","Pourriez-vous nettoyer ma chambre ?","Cet article est-il en promotion ?","Ce bus va-t-il à la mairie ?","Ai-je bien compris ?","Pourriez-vous réexpliquer cette partie ?"],"de":["Die Rechnung, bitte.","Könnten Sie mein Zimmer reinigen?","Ist dieser Artikel reduziert?","Fährt dieser Bus zum Rathaus?","Habe ich das richtig verstanden?","Könnten Sie diesen Teil noch einmal erklären?"],"vi":["Cho tôi xin hóa đơn.","Có thể dọn phòng giúp tôi không?","Món này có giảm giá không?","Xe buýt này có đến tòa thị chính không?","Tôi hiểu đúng chưa?","Bạn có thể giải thích lại phần này không?"],"th":["ขอเช็กบิลหน่อย","ช่วยทำความสะอาดห้องให้หน่อยได้ไหม","สินค้านี้ลดราคาไหม","รถเมล์คันนี้ไปศาลากลางไหม","ฉันเข้าใจถูกไหม","ช่วยอธิบายส่วนนี้อีกครั้งได้ไหม"]}
CORE_CONTEXTS=CONTEXTS
from speaking_loop.lessons import OPTIONAL_CONTEXTS
CONTEXTS=CORE_CONTEXTS+tuple(OPTIONAL_CONTEXTS)
def practice_bank(target,context):
    base=lesson(target,context)
    if context in OPTIONAL_CONTEXTS:
        return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":context+"-01","text":base["example"]}],"scope":"starter_examples_pending_native_review"}
    return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":context+"-01","text":base["example"]},{"id":context+"-02","text":ALTERNATES[target][CONTEXTS.index(context)]},{"id":context+"-03","text":THIRD[target][CONTEXTS.index(context)]},{"id":context+"-04","text":FOURTH[target][CONTEXTS.index(context)]}],"scope":"starter_examples_pending_native_review"}
