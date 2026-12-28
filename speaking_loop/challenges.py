from speaking_loop.lessons import lesson
TASKS={
"restaurant":("Request an item politely","Ask about an alternative if unavailable"),
"hotel":("Request help or an item","Clarify when it will be available"),
"shop":("Ask for information about an item","Compare two alternatives"),
"transport":("Ask for route information","Clarify a transfer or alternative route"),
"daily":("Ask someone to clarify","Confirm your understanding in your own words"),
"classroom":("Request an explanation","Ask for an example and summarize it")}
def challenge(target,context,level):
    task=lesson(target,context)
    if level not in ("starter","guided","independent"):
        raise ValueError("Unknown challenge level")
    basic,extended=TASKS[context]
    return {"target":target,"context":context,"skill":task["skill"],"level":level,
        "objective":basic,"extension":extended if level=="independent" else None,
        "example":task["example"] if level=="starter" else None,
        "hint":task["focus"] if level=="guided" else None,
        "rubric":["task_completion","contextual_appropriateness","comprehensibility"],
        "scope":"practice_complexity_not_certified_proficiency"}
