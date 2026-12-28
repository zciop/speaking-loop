"""Starter story progression based on provisional learning evidence."""
from speaking_loop.characters import CHARACTERS

STORIES={
 "restaurant":{"title":"First encounter","context":"restaurant","next":"hotel"},
 "hotel":{"title":"A new destination","context":"hotel","next":None},
}

def story_state(summary,character):
    if character not in CHARACTERS:
        raise ValueError("Unknown character")
    skill=next((s for s in summary["skills"] if s["skill"]=="polite_request"),{})
    contexts=skill.get("successful_contexts",0)
    return {"character":character,"chapters":[
        {"id":"restaurant",**STORIES["restaurant"],"unlocked":True},
        {"id":"hotel",**STORIES["hotel"],"unlocked":contexts>=1}],
        "transfer_observed":skill.get("transfer_observed",False),
        "source":"provisional_model_evidence",
        "relationship_score":None}
