"""Fixed interval review of starter pragmatic checks, not proficiency."""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone, timedelta
from speaking_loop.culture import cultural_context

class CultureReview:
    def __init__(self,path):
        self.path=path
    def connect(self):
        db=sqlite3.connect(self.path)
        db.execute("CREATE TABLE IF NOT EXISTS culture_review (learner TEXT,target TEXT,context TEXT,correct INTEGER,due TEXT,PRIMARY KEY(learner,target,context))")
        return db
    def record(self,p,context,choice,now=None):
        cultural_context(p.target,context)
        if choice not in ("correct","retry"):
            raise ValueError("Unknown choice")
        now=now or datetime.now(timezone.utc)
        correct=choice=="correct"
        due=now+timedelta(days=1 if correct else 0)
        with closing(self.connect()) as db,db:
            db.execute("INSERT INTO culture_review VALUES (?,?,?,?,?) ON CONFLICT(learner,target,context) DO UPDATE SET correct=excluded.correct,due=excluded.due",(p.learner_id,p.target,context,int(correct),due.isoformat()))
        return {"correct":correct,"due":due.isoformat(),"scope":"starter_pragmatics"}
    def due(self,p,now=None):
        now=now or datetime.now(timezone.utc)
        with closing(self.connect()) as db:
            rows=db.execute("SELECT context,due FROM culture_review WHERE learner=? AND target=? AND due<=? ORDER BY due,context",(p.learner_id,p.target,now.isoformat())).fetchall()
        return [{"context":r[0],"due":r[1]} for r in rows]
