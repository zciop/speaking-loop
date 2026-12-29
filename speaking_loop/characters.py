from speaking_loop.core import LANGUAGES

CHARACTERS = {
 "tutor": "Explain errors and give one concise correction.",
 "friend": "Have a natural conversation and avoid interrupting every mistake.",
 "roleplay": "Act as a fictional conversation partner in the selected scenario.",
 "interviewer": "Ask one interview question at a time.",
 "coach": "Help the learner reflect on progress without inventing scores.",
}

PERSONAS={
 "tutor":{"name":"Mira","style":"patient, precise, supportive","goal":"help learners notice and repair errors"},
 "friend":{"name":"Noa","style":"warm, curious, casual","goal":"build conversational confidence"},
 "roleplay":{"name":"Ren","style":"immersive, scenario-specific","goal":"complete realistic tasks"},
 "interviewer":{"name":"Alex","style":"professional, constructive","goal":"practice structured responses"},
 "coach":{"name":"Sora","style":"reflective, encouraging","goal":"transfer skills to unfamiliar situations"},
}
def relationship_guidance(turns,contexts):
    if turns>=10 and contexts>=3:
        return "Established practice partner: refer only to actual saved learning evidence and invite a new challenge."
    if turns>=3:
        return "Returning practice partner: acknowledge prior practice without inventing personal memories."
    return "New practice partner: introduce your role briefly and avoid assumed familiarity."

def messages(profile, character, context, utterance):
    if character not in CHARACTERS:
        raise ValueError("Unknown character")
    if context not in ("restaurant","hotel","daily","interview","shop","transport","classroom","airport","hospital","cafe","work","friends","phone"):
        raise ValueError("Unknown context")
    if not utterance.strip() or len(utterance)>4000:
        raise ValueError("Invalid utterance")
    target = LANGUAGES[profile.target][0]
    return [{"role":"system","content":f"You are {PERSONAS[character]['name']}, a fictional language learning partner. Style: {PERSONAS[character]['style']}. Goal: {PERSONAS[character]['goal']}. {CHARACTERS[character]} Never imply a real human relationship. Target language: {target}. Explanation language code: {profile.native}. Scenario: {context}. Never claim to have measured pronunciation from text."},
            {"role":"user","content":utterance}]

def story_direction(character,context,choices):
    from speaking_loop.journey import CHOICES
    choice=choices.get(context)
    if choice not in CHOICES.get(context,()):
        return ""
    objective=choice.replace("_"," ")
    approaches={"tutor":"Teach the selected objective, then ask for an independent attempt.","friend":"Respond casually and invite a natural follow-up.","roleplay":"Play the scenario counterpart and introduce one plausible complication.","interviewer":"Ask for a concise response and one clarification.","coach":"Ask the learner to attempt the objective before giving feedback."}
    return f"Current fictional branch objective: {objective}. {approaches[character]} Keep the selected objective distinct from other branches; never claim completion without evidence."


def learning_direction(character, plan):
    """Share bounded curriculum metadata, not another partner's dialogue."""
    approaches = {
        "tutor": "Explain one relevant concept and invite a retry.",
        "friend": "Invite a natural exchange related to the learning goal.",
        "roleplay": "Offer a realistic task related to the learning goal.",
        "interviewer": "Ask one structured question at the selected level.",
        "coach": "Invite reflection and independent practice.",
    }
    follow_up = plan.get("follow_up") or {}
    kind = follow_up.get("kind")
    if kind not in ("expression_review", "independent_transfer", "voice_review"):
        kind = "none"
    return {"goal": plan["goal"], "level": plan["level"], "minutes": plan["minutes"],
            "follow_up_kind": kind, "approach": approaches[character],
            "scope": "curriculum_metadata_only"}
