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
def guide(target):
    if target not in GUIDES: raise ValueError("Unsupported language")
    focus,instruction=GUIDES[target]
    return {"target":target,"focus":focus,"instruction":instruction,"scope":"practice_guidance_only","score":None}
