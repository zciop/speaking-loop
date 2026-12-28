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
