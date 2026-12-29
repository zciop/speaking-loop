import sqlite3
from contextlib import closing
from speaking_loop.curriculum import next_activity
from speaking_loop.evidence import Evidence
from speaking_loop.expression_memory import ExpressionMemory
from speaking_loop.transfer_assessment import TransferEvidence
from speaking_loop.transfer_tasks import TASKS,transfer_task
GOALS={"travel":("restaurant","hotel","shop","transport","airport","cafe"),"daily":("daily","shop","restaurant","friends","hospital","cafe"),"study":("classroom","daily","phone"),"work":("work","phone","daily","classroom")}
LEVELS=("starter","guided","independent")
class Goals:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS goals (learner TEXT,target TEXT,goal TEXT,level TEXT,minutes INTEGER,PRIMARY KEY(learner,target))")
    def set(self,p,goal,level,minutes):
        if goal not in GOALS or level not in LEVELS or not 5<=minutes<=60:
            raise ValueError("Invalid learning goal")
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("INSERT INTO goals VALUES (?,?,?,?,?) ON CONFLICT(learner,target) DO UPDATE SET goal=excluded.goal,level=excluded.level,minutes=excluded.minutes",(p.learner_id,p.target,goal,level,minutes))
    def plan(self,p,include_voice=False):
        with closing(sqlite3.connect(self.path)) as db:
            row=db.execute("SELECT goal,level,minutes FROM goals WHERE learner=? AND target=?",(p.learner_id,p.target)).fetchone()
        goal,level,minutes=row or ("travel","starter",10)
        summary=Evidence(self.path).summary(p)
        activity=next_activity(p,summary,GOALS[goal])
        due=ExpressionMemory(self.path).review(p)
        trials=TransferEvidence(self.path).summary(p)
        attempted={r["skill"] for r in trials["results"]}
        eligible={r["skill"] for r in summary["skills"] if r["transfer_observed"] and not r["review_due"]}
        novel=next((transfer_task(k) for k in TASKS if k not in attempted and transfer_task(k)["skill"] in eligible),None)
        if novel is None:
            novel=next((transfer_task(r["task_id"]) for r in trials["latest"] if r["outcome"]=="needs_practice" and transfer_task(r["task_id"])["skill"] in eligible),None)
        follow_up={"kind":"expression_review","item":due[0]} if due else ({"kind":"independent_transfer","task":novel} if novel else None)
        if include_voice and follow_up is None:
            from speaking_loop.voice_practice import VoicePractice
            voice_due=VoicePractice(self.path).summary(p)["due"]
            if voice_due:
                follow_up={"kind":"voice_review","reference":voice_due[0]["reference"],"scope":"text_only_fixed_interval"}
        guidance={"starter":"Show the example before practice.","guided":"Give a hint before showing the example.","independent":"Attempt without a hint, then review feedback."}[level]
        return {"follow_up":follow_up,"goal":goal,"level":level,"minutes":minutes,"preferred_contexts":GOALS[goal],"activity":activity,"guidance":guidance,"scope":"starter_content_self_selected_level","mission":{"context":activity.get("lesson",{}).get("context"),"objective":{"introduce":"Practice the new skill","review_due":"Refresh the skill","transfer_practice":"Use the skill in a new context"}[activity["reason"]],"completed":False} if activity["status"]=="activity" else None}
