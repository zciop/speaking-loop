import sqlite3
from contextlib import closing
from datetime import datetime,timezone,timedelta
from speaking_loop.content_bank import practice_bank,CONTEXTS
class ExpressionMemory:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS expression_memory (learner TEXT,target TEXT,item TEXT,streak INTEGER,due TEXT,PRIMARY KEY(learner,target,item))")
    def record(self,p,context,item,success,now=None):
        if item not in {x["id"] for x in practice_bank(p.target,context)["items"]}: raise ValueError("Unknown expression")
        now=now or datetime.now(timezone.utc)
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("BEGIN IMMEDIATE")
            row=db.execute("SELECT streak FROM expression_memory WHERE learner=? AND target=? AND item=?",(p.learner_id,p.target,item)).fetchone()
            streak=min(5,(row[0] if row else 0)+1) if success else 0
            due=(now+timedelta(days=[0,1,3,7,14,30][streak])).isoformat()
            db.execute("INSERT INTO expression_memory VALUES (?,?,?,?,?) ON CONFLICT(learner,target,item) DO UPDATE SET streak=excluded.streak,due=excluded.due",(p.learner_id,p.target,item,streak,due))
        return {"item":item,"streak":streak,"due":due,"source":"self_report"}
    def review(self,p,now=None):
        now=now or datetime.now(timezone.utc)
        with closing(sqlite3.connect(self.path)) as db:
            rows=dict((item,due) for item,due in db.execute("SELECT item,due FROM expression_memory WHERE learner=? AND target=?",(p.learner_id,p.target)))
        return [{"context":c,**x,"due":rows[x["id"]]} for c in CONTEXTS for x in practice_bank(p.target,c)["items"] if x["id"] in rows and rows[x["id"]]<=now.isoformat()]
