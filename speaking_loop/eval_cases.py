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
