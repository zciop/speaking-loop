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
OPTIONAL_MORE={"ko":["탑승은 몇 시에 시작해요?","이 항공편은 지연됐나요?","수하물 찾는 곳은 어디예요?","접수 좀 부탁드려요.","예약을 변경해 주세요.","예약 확인서를 보여 주세요.","아이스커피 주세요.","우유를 빼 주세요.","포장해 주세요.","마감일을 다시 알려 주세요.","이 부분의 뜻을 설명해 주세요.","제가 이해한 게 맞나요?","토요일에 시간 있어요?","어디서 만날까요?","몇 시가 편해요?","조금 더 크게 말씀해 주세요.","성함을 다시 알려 주세요.","전화번호를 다시 말씀해 주세요."],"en":["When does boarding start?","Is this flight delayed?","Where is baggage claim?","Could you check me in?","Could you reschedule my appointment?","Could I see my appointment confirmation?","Could I have an iced coffee?","Could you leave out the milk?","Could I have it to go?","Could you repeat the deadline?","Could you explain what this part means?","Have I understood the task correctly?","Are you free on Saturday?","Where shall we meet?","What time works for you?","Could you speak a little louder?","Could you repeat your name?","Could you repeat the phone number?"],"ja":["搭乗は何時からですか。","この便は遅れていますか。","手荷物受取所はどこですか。","受付をお願いします。","予約を変更していただけますか。","予約確認書を見せていただけますか。","アイスコーヒーをお願いします。","ミルク抜きでお願いします。","持ち帰りでお願いします。","締め切りをもう一度教えてください。","この部分の意味を説明してください。","この理解で合っていますか。","土曜日は空いていますか。","どこで会いましょうか。","何時が都合いいですか。","もう少し大きな声でお願いします。","お名前をもう一度お願いします。","電話番号をもう一度お願いします。"],"zh-Hans":["几点开始登机？","这个航班延误了吗？","行李提取处在哪里？","请帮我办理挂号。","请帮我改一下预约。","可以给我看看预约确认单吗？","请给我一杯冰咖啡。","请不要加牛奶。","请帮我打包。","请再告诉我截止日期。","请解释一下这部分的意思。","我理解得对吗？","你周六有空吗？","我们在哪里见面？","你几点方便？","请说大声一点。","请再说一下您的名字。","请再说一遍电话号码。"],"zh-Hant":["幾點開始登機？","這個航班延誤了嗎？","行李提領處在哪裡？","請幫我辦理掛號。","請幫我改一下預約。","可以給我看看預約確認單嗎？","請給我一杯冰咖啡。","請不要加牛奶。","請幫我外帶。","請再告訴我截止日期。","請解釋一下這部分的意思。","我理解得對嗎？","你週六有空嗎？","我們在哪裡見面？","你幾點方便？","請說大聲一點。","請再說一下您的名字。","請再說一遍電話號碼。"],"es":["¿A qué hora empieza el embarque?","¿Está retrasado este vuelo?","¿Dónde se recoge el equipaje?","¿Me puede registrar, por favor?","¿Podría cambiar mi cita?","¿Me puede mostrar la confirmación de mi cita?","Un café con hielo, por favor.","Sin leche, por favor.","Para llevar, por favor.","¿Puede repetir la fecha límite?","¿Puede explicar qué significa esta parte?","¿He entendido bien la tarea?","¿Estás libre el sábado?","¿Dónde quedamos?","¿Qué hora te viene bien?","¿Puede hablar un poco más alto?","¿Puede repetir su nombre?","¿Puede repetir el número de teléfono?"],"fr":["À quelle heure commence l’embarquement ?","Ce vol est-il retardé ?","Où récupère-t-on les bagages ?","Pourriez-vous m’enregistrer à l’accueil ?","Pourriez-vous déplacer mon rendez-vous ?","Puis-je voir la confirmation de mon rendez-vous ?","Un café glacé, s’il vous plaît.","Sans lait, s’il vous plaît.","À emporter, s’il vous plaît.","Pourriez-vous répéter la date limite ?","Pourriez-vous expliquer cette partie ?","Ai-je bien compris la tâche ?","Tu es libre samedi ?","On se retrouve où ?","Quelle heure t’arrange ?","Pourriez-vous parler un peu plus fort ?","Pourriez-vous répéter votre nom ?","Pourriez-vous répéter le numéro de téléphone ?"],"de":["Wann beginnt das Boarding?","Hat dieser Flug Verspätung?","Wo ist die Gepäckausgabe?","Könnten Sie mich bitte anmelden?","Könnten Sie meinen Termin verschieben?","Könnte ich meine Terminbestätigung sehen?","Einen Eiskaffee, bitte.","Bitte ohne Milch.","Zum Mitnehmen, bitte.","Könnten Sie die Frist wiederholen?","Könnten Sie diesen Teil erklären?","Habe ich die Aufgabe richtig verstanden?","Hast du am Samstag Zeit?","Wo treffen wir uns?","Welche Uhrzeit passt dir?","Könnten Sie etwas lauter sprechen?","Könnten Sie Ihren Namen wiederholen?","Könnten Sie die Telefonnummer wiederholen?"],"vi":["Mấy giờ bắt đầu lên máy bay?","Chuyến bay này có bị trễ không?","Chỗ nhận hành lý ở đâu?","Xin làm thủ tục tiếp nhận giúp tôi.","Xin đổi lịch hẹn giúp tôi.","Cho tôi xem xác nhận lịch hẹn được không?","Cho tôi một ly cà phê đá.","Xin đừng thêm sữa.","Cho tôi mang đi.","Bạn có thể nhắc lại hạn chót không?","Bạn có thể giải thích phần này không?","Tôi hiểu đúng nhiệm vụ chưa?","Thứ Bảy bạn có rảnh không?","Chúng ta gặp nhau ở đâu?","Bạn tiện lúc mấy giờ?","Bạn có thể nói to hơn một chút không?","Bạn có thể nhắc lại tên không?","Bạn có thể nhắc lại số điện thoại không?"],"th":["เริ่มขึ้นเครื่องกี่โมง","เที่ยวบินนี้ล่าช้าไหม","จุดรับกระเป๋าอยู่ที่ไหน","ช่วยลงทะเบียนให้หน่อยได้ไหม","ช่วยเลื่อนนัดให้หน่อยได้ไหม","ขอดูใบยืนยันการนัดหมายได้ไหม","ขอกาแฟเย็นหนึ่งแก้ว","ไม่ใส่นมนะ","ขอแบบกลับบ้าน","ช่วยบอกกำหนดส่งอีกครั้งได้ไหม","ช่วยอธิบายส่วนนี้ได้ไหม","ฉันเข้าใจงานถูกต้องไหม","วันเสาร์ว่างไหม","เจอกันที่ไหนดี","สะดวกกี่โมง","ช่วยพูดดังขึ้นหน่อยได้ไหม","ช่วยบอกชื่ออีกครั้งได้ไหม","ช่วยบอกเบอร์โทรอีกครั้งได้ไหม"]}
def practice_bank(target,context):
    base=lesson(target,context)
    if context in OPTIONAL_CONTEXTS:
        offset=list(OPTIONAL_CONTEXTS).index(context)*3
        examples=[base["example"]]+OPTIONAL_MORE[target][offset:offset+3]
        return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":f"{context}-{i:02d}","text":value} for i,value in enumerate(examples,1)],"scope":"starter_examples_pending_native_review"}
    return {"target":target,"context":context,"skill":base["skill"],"items":[{"id":context+"-01","text":base["example"]},{"id":context+"-02","text":ALTERNATES[target][CONTEXTS.index(context)]},{"id":context+"-03","text":THIRD[target][CONTEXTS.index(context)]},{"id":context+"-04","text":FOURTH[target][CONTEXTS.index(context)]}],"scope":"starter_examples_pending_native_review"}
