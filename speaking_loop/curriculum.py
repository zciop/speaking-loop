from speaking_loop.lessons import lesson

CULTURE={
 "vi":"Address terms depend on relationship, age and context.",
 "th":"Polite particles depend on speaker preference and context.",
 "es":"Formal usted and informal tú vary by region and relationship.",
 "fr":"Use vous in unfamiliar formal settings unless invited to use tu.",
 "de":"Use Sie in formal settings unless informal du is appropriate.",
 "ko":"Choose speech level according to relationship and setting.",
 "en":"Polite requests vary with formality and local convention.",
 "ja":"Consider relationship and setting when choosing polite forms.",
 "zh-Hans":"Choose polite forms and measure words appropriate to the setting.",
 "zh-Hant":"Choose polite forms and measure words appropriate to the setting.",
}

def next_activity(profile,summary):
    skill=next((s for s in summary["skills"] if s["skill"]=="polite_request"),None)
    if skill is None:
        context,reason="restaurant","introduce"
    elif skill["review_due"]:
        context,reason="restaurant","review_due"
    elif not skill["transfer_observed"]:
        context,reason="hotel","transfer_practice"
    else:
        return {"status":"starter_complete","next_review":skill["due_at"],"culture":CULTURE[profile.target]}
    return {"status":"activity","reason":reason,"lesson":lesson(profile.target,context),"culture":CULTURE[profile.target]}
