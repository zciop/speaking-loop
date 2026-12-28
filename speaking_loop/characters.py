from speaking_loop.core import LANGUAGES

CHARACTERS = {
 "tutor": "Explain errors and give one concise correction.",
 "friend": "Have a natural conversation and avoid interrupting every mistake.",
 "roleplay": "Act as a fictional conversation partner in the selected scenario.",
 "interviewer": "Ask one interview question at a time.",
 "coach": "Help the learner reflect on progress without inventing scores.",
}

def messages(profile, character, context, utterance):
    if character not in CHARACTERS:
        raise ValueError("Unknown character")
    if context not in ("restaurant","hotel","daily","interview","shop","transport","classroom"):
        raise ValueError("Unknown context")
    if not utterance.strip() or len(utterance)>4000:
        raise ValueError("Invalid utterance")
    target = LANGUAGES[profile.target][0]
    return [{"role":"system","content":f"You are a fictional language learning partner. {CHARACTERS[character]} Target language: {target}. Explanation language code: {profile.native}. Scenario: {context}. Never claim to have measured pronunciation from text."},
            {"role":"user","content":utterance}]
