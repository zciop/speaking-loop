from speaking_loop.lessons import lesson, SKILL_CONTEXTS, OPTIONAL_CONTEXTS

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

def next_activity(profile,summary,preferred_contexts=()):
    pool={k:tuple(sorted(v+tuple(c for c in preferred_contexts if OPTIONAL_CONTEXTS.get(c)==k),key=lambda c:preferred_contexts.index(c) if c in preferred_contexts else len(preferred_contexts))) for k,v in SKILL_CONTEXTS.items()}
    ordered=sorted(pool.items(),key=lambda item:min((preferred_contexts.index(c) for c in item[1] if c in preferred_contexts),default=len(preferred_contexts)))
    known={s["skill"]:s for s in summary["skills"]}
    for skill,contexts in ordered:
        s=known.get(skill)
        if s and s["review_due"]:
            failed=s.get("practice_needed_contexts",[])
            chosen=next((c for c in contexts if c in failed),None)
            if chosen is None:
                chosen=next((c for c in failed if OPTIONAL_CONTEXTS.get(c)==skill),None)
            return activity(profile,chosen or next((c for c in contexts if c not in s.get("demonstrated_contexts",[])),contexts[0]),"review_due")
    for skill,contexts in ordered:
        s=known.get(skill)
        if not s:
            return activity(profile,contexts[0],"introduce")
        if not s["transfer_observed"]:
            return activity(profile,next((c for c in contexts if c not in s.get("demonstrated_contexts",[contexts[0]])),contexts[0]),"transfer_practice")
    return {"status":"starter_complete","next_review":min(known[k]["due_at"] for k in SKILL_CONTEXTS),"culture":CULTURE[profile.target]}

def activity(profile,context,reason):
    return {"status":"activity","reason":reason,"lesson":lesson(profile.target,context),"culture":CULTURE[profile.target]}
