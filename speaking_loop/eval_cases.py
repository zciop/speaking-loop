# Authored seed labels; independent native review required.
CASES={
"ko":("연필 좀 빌려 주시겠어요?","오늘 날씨가 좋네요."),
"en":("Could I borrow a pencil, please?","The weather is nice today."),
"ja":("鉛筆を貸していただけますか。","今日はいい天気ですね。"),
"zh-Hans":("请问，可以借我一支铅笔吗？","今天天气很好。"),
"zh-Hant":("請問，可以借我一支鉛筆嗎？","今天天氣很好。"),
"es":("¿Me podría prestar un lápiz, por favor?","Hoy hace buen tiempo."),
"fr":("Pourriez-vous me prêter un crayon, s'il vous plaît ?","Il fait beau aujourd'hui."),
"de":("Könnten Sie mir bitte einen Bleistift leihen?","Heute ist schönes Wetter."),
"vi":("Cho tôi mượn một cây bút chì được không ạ?","Hôm nay trời đẹp."),
"th":("ขอยืมดินสอหน่อยได้ไหมครับ","วันนี้อากาศดี")
}
def cases():
    for target,pair in CASES.items():
        for i,(utterance,expected) in enumerate(zip(pair,("demonstrated","needs_practice"))):
            yield {"id":f"{target}-{i}","target":target,"skill":"polite_request","utterance":utterance,"expected":expected,"label_status":"author_seed_unreviewed"}

EXTRA={
"ko":("입장료가 무료인가요?","예약 안내를 다시 말씀해 주시겠어요?"),
"en":("Is admission free?","Could you repeat the appointment instructions?"),
"ja":("入場料は無料ですか。","予約の案内をもう一度説明していただけますか。"),
"zh-Hans":("请问，入场免费吗？","能再说一遍预约说明吗？"),
"zh-Hant":("請問，入場免費嗎？","能再說一遍預約說明嗎？"),
"es":("¿La entrada es gratuita?","¿Podría repetir las instrucciones de la cita?"),
"fr":("L'entrée est-elle gratuite ?","Pourriez-vous répéter les consignes du rendez-vous ?"),
"de":("Ist der Eintritt kostenlos?","Könnten Sie die Hinweise zum Termin wiederholen?"),
"vi":("Vào cửa có miễn phí không ạ?","Anh chị có thể nhắc lại hướng dẫn về lịch hẹn không ạ?"),
"th":("เข้าชมฟรีไหมครับ","ช่วยอธิบายคำแนะนำเกี่ยวกับการนัดหมายอีกครั้งได้ไหมครับ")
}
seed_cases=cases
def cases():
    yield from seed_cases()
    for target,pair in EXTRA.items():
        for skill,positive in zip(("information_question","clarification"),pair):
            for i,(utterance,expected) in enumerate(((positive,"demonstrated"),(CASES[target][0],"needs_practice"))):
                yield {"id":f"{target}-{skill}-{i}","target":target,"skill":skill,"utterance":utterance,"expected":expected,"label_status":"author_seed_unreviewed"}

ALTERNATIVES={
"ko":("혹시 연필 하나 빌릴 수 있을까요?","무료로 관람할 수 있나요?","죄송하지만 예약 안내를 한 번 더 부탁드립니다."),
"en":("May I use a pencil for a moment?","Do visitors have to pay to get in?","Sorry, could you go over the appointment instructions again?"),
"ja":("鉛筆を一本お借りしてもよろしいですか。","見学に料金はかかりますか。","すみません、予約についてもう一度ご説明ください。"),
"zh-Hans":("您好，能借一支铅笔用一下吗？","参观需要买票吗？","不好意思，预约的说明能再讲一次吗？"),
"zh-Hant":("您好，能借一支鉛筆用一下嗎？","參觀需要買票嗎？","不好意思，預約的說明能再講一次嗎？"),
"es":("¿Sería posible tomar prestado un lápiz?","¿Hay que pagar para entrar?","Disculpe, ¿me explica otra vez las indicaciones de la cita?"),
"fr":("Puis-je emprunter un crayon, s'il vous plaît ?","Faut-il payer pour entrer ?","Excusez-moi, pouvez-vous redonner les consignes du rendez-vous ?"),
"de":("Dürfte ich mir einen Bleistift ausleihen?","Muss man für den Eintritt bezahlen?","Entschuldigung, könnten Sie die Terminhinweise noch einmal erklären?"),
"vi":("Tôi có thể mượn một cây bút chì không ạ?","Khách tham quan có phải trả phí vào cửa không ạ?","Xin lỗi, anh chị có thể giải thích lại hướng dẫn về lịch hẹn không ạ?"),
"th":("ขออนุญาตยืมดินสอสักแท่งได้ไหมครับ","ต้องเสียค่าเข้าชมหรือเปล่าครับ","ขอโทษครับ ช่วยอธิบายเรื่องการนัดหมายอีกครั้งได้ไหมครับ")
}
previous_cases=cases
def cases():
    yield from previous_cases()
    for target,answers in ALTERNATIVES.items():
        for skill,answer in zip(("polite_request","information_question","clarification"),answers):
            yield {"id":f"{target}-{skill}-alt","target":target,"skill":skill,"utterance":answer,"expected":"demonstrated","label_status":"author_seed_unreviewed"}

alternate_cases=cases
def cases():
    yield from alternate_cases()
    for target,answers in ALTERNATIVES.items():
        skills=("polite_request","information_question","clarification")
        for i,skill in enumerate(skills):
            yield {"id":f"{target}-{skill}-mismatch","target":target,"skill":skill,"utterance":answers[(i+1)%3],"expected":"needs_practice","label_status":"author_seed_unreviewed"}
