import sqlite3
from contextlib import closing
from speaking_loop.curriculum import next_activity
from speaking_loop.evidence import Evidence
GOALS={"travel":("restaurant","hotel","shop","transport"),"daily":("daily","shop","restaurant"),"study":("classroom","daily"),"work":("daily","classroom")}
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
    def plan(self,p):
        with closing(sqlite3.connect(self.path)) as db:
            row=db.execute("SELECT goal,level,minutes FROM goals WHERE learner=? AND target=?",(p.learner_id,p.target)).fetchone()
        goal,level,minutes=row or ("travel","starter",10)
        summary=Evidence(self.path).summary(p)
        activity=next_activity(p,summary,GOALS[goal])
        guidance={"starter":"Show the example before practice.","guided":"Give a hint before showing the example.","independent":"Attempt without a hint, then review feedback."}[level]
        return {"goal":goal,"level":level,"minutes":minutes,"preferred_contexts":GOALS[goal],"activity":activity,"guidance":guidance,"scope":"starter_content_self_selected_level","mission":{"context":activity.get("lesson",{}).get("context"),"objective":{"introduce":"Practice the new skill","review_due":"Refresh the skill","transfer_practice":"Use the skill in a new context"}[activity["reason"]],"completed":False} if activity["status"]=="activity" else None}
