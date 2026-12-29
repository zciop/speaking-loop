"""Starter pragmatic guidance; not universal cultural rules."""
from speaking_loop.lessons import lesson

REGISTER = {
    "ko": "Polite endings are useful with unfamiliar interlocutors; adapt to the relationship.",
    "en": "Modal requests can soften a request; directness varies with context.",
    "ja": "Polite forms are a useful starting point with unfamiliar interlocutors.",
    "zh-Hans": "Polite request markers and forms of address depend on the relationship.",
    "zh-Hant": "Polite request markers and forms of address vary by region and relationship.",
    "es": "Choice of familiar or formal address varies by region and relationship.",
    "fr": "Choose tu or vous according to the relationship and setting.",
    "de": "Choose du or Sie according to the relationship and setting.",
    "vi": "Forms of address depend on relationship and context; ask when uncertain.",
    "th": "Polite particles depend on speaker preference and context.",
}
CONTEXT = {
    "restaurant":"Make a clear request without assuming familiarity.",
    "hotel":"State the request and clarify practical details.",
    "shop":"Ask for information before making a decision.",
    "transport":"Ask clearly and confirm the destination.",
    "daily":"Adjust familiarity to the relationship.",
    "classroom":"Ask for clarification without assuming a fixed hierarchy.",
    "airport":"Prioritize clear information and confirmation.",
    "hospital":"Prioritize accurate information over stylistic formality.",
    "cafe":"Use a clear request appropriate to the setting.",
    "work":"Adapt formality to the workplace and interlocutor.",
    "friends":"Respect the other person's preferred level of familiarity.",
    "phone":"Confirm important details explicitly.",
}
def cultural_context(target, context):
    example = lesson(target, context)
    return {"target":target,"context":context,"example":example["example"],
            "register":REGISTER[target],"guidance":CONTEXT[context],
            "scope":"starter_pragmatics","review_status":"not_native_reviewed",
            "caveat":"Usage varies by region, relationship and individual preference; these are suggestions, not universal rules."}
