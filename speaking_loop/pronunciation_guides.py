GUIDES={
"ko":("받침","받침과 다음 음절의 연결을 듣고 따라 하세요."),
"en":("word stress","Listen for the stressed syllable and compare its duration."),
"ja":("mora timing","Practice short and long vowels with distinct mora lengths."),
"zh-Hans":("lexical tones","Listen to the tone of each syllable before repeating."),
"zh-Hant":("lexical tones","Listen to the tone of each syllable before repeating."),
"es":("word stress","Identify the stressed syllable before repeating."),
"fr":("rhythmic groups","Listen for the rhythm of the phrase as a group."),
"de":("vowel length","Listen to contrasting short and long vowels."),
"vi":("lexical tones","Use a reference from the same regional variety."),
"th":("tones and vowel length","Listen separately for vowel length and tone.")
}
DRILLS={
"ko":[("받침","밤 / 밥"),("연음","옷이 / 꽃이")],
"en":[("word stress","REcord / reCORD"),("vowel contrast","ship / sheep")],
"ja":[("mora timing","おばさん / おばあさん"),("gemination","きて / きって")],
"zh-Hans":[("lexical tones","妈 / 麻 / 马 / 骂"),("tone sequence","你好 / 很好")],
"zh-Hant":[("lexical tones","媽 / 麻 / 馬 / 罵"),("tone sequence","你好 / 很好")],
"es":[("word stress","papa / papá"),("tap and trill","pero / perro")],
"fr":[("nasal vowel contrast","beau / bon"),("liaison","les amis")],
"de":[("vowel length","Stadt / Staat"),("vowel contrast","bitte / biete")],
"vi":[("lexical tones","ma / má / mà / mả / mã / mạ"),("regional reference","xin chào")],
"th":[("lexical tones","มา / ม้า / หมา"),("vowel length","มัน / มาน")]
}
def guide(target):
    if target not in GUIDES: raise ValueError("Unsupported language")
    focus,instruction=GUIDES[target]
    return {"target":target,"focus":focus,"instruction":instruction,"drills":[{"id":f"{target}-{i+1}","focus":axis,"text":sample} for i,(axis,sample) in enumerate(DRILLS[target])],"scope":"practice_guidance_only","score":None}
