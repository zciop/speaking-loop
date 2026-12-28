"""Sequential starter story based on provisional evidence."""
from speaking_loop.characters import CHARACTERS
from speaking_loop.lessons import SKILL_CONTEXTS
TITLES={"restaurant":"식당에서 첫 만남","hotel":"호텔에서 다시 만나기","shop":"쇼핑하기","transport":"목적지 찾아가기","daily":"친구와 대화하기","classroom":"새로운 수업"}
MISSION={"tutor":"Explain and practice the target expression","friend":"Use the expression in a natural conversation","roleplay":"Complete the scenario objective","interviewer":"Respond clearly to a follow-up question","coach":"Retry independently and reflect on feedback"}
def story_state(summary,character):
    if character not in CHARACTERS:
        raise ValueError("Unknown character")
    known={s["skill"]:s for s in summary["skills"]}
    chapters=[]
    unlocked=True
    for skill,contexts in SKILL_CONTEXTS.items():
        s=known.get(skill,{})
        first,second=contexts
        chapters.append({"id":first,"title":TITLES[first],"context":first,"unlocked":unlocked})
        first_done=first in s.get("demonstrated_contexts",[first] if s.get("successful_contexts",0)>=1 else [])
        chapters.append({"id":second,"title":TITLES[second],"context":second,"unlocked":unlocked and first_done})
        unlocked=unlocked and s.get("transfer_observed",False)
    for chapter in chapters:
        chapter["mission"]=MISSION[character]
    return {"character":character,"chapters":chapters,"transfer_observed":known.get("polite_request",{}).get("transfer_observed",False),"source":"provisional_model_evidence","relationship_score":None}
