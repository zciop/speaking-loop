"""Opt-in text-only practice history and fixed review intervals."""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone, timedelta

class VoicePractice:
    def __init__(self,path):
        self.path=path
    def connect(self):
        db=sqlite3.connect(self.path)
        db.row_factory=sqlite3.Row
        db.execute("""CREATE TABLE IF NOT EXISTS voice_practice (
            learner TEXT NOT NULL, target TEXT NOT NULL, reference TEXT NOT NULL,
            transcript TEXT NOT NULL, created TEXT NOT NULL, due TEXT NOT NULL)""")
        return db
    def record(self,p,reference,transcript,now=None):
        if not reference.strip() or not transcript.strip():
            raise ValueError("Empty practice")
        now=now or datetime.now(timezone.utc)
        with closing(self.connect()) as db,db:
            db.execute("INSERT INTO voice_practice VALUES (?,?,?,?,?,?)",
                (p.learner_id,p.target,reference,transcript,now.isoformat(),(now+timedelta(days=1)).isoformat()))
            db.execute("""DELETE FROM voice_practice WHERE learner=? AND target=? AND rowid NOT IN
                (SELECT rowid FROM voice_practice WHERE learner=? AND target=? ORDER BY rowid DESC LIMIT 200)""",
                (p.learner_id,p.target,p.learner_id,p.target))
    def summary(self,p,now=None):
        now=now or datetime.now(timezone.utc)
        with closing(self.connect()) as db:
            rows=[dict(r) for r in db.execute("SELECT reference,transcript,created,due FROM voice_practice WHERE learner=? AND target=? ORDER BY rowid DESC",(p.learner_id,p.target))]
        latest={}
        for row in rows:
            latest.setdefault(row["reference"],row)
        from speaking_loop.pronunciation_guides import guide
        drills=guide(p.target)["drills"]
        focus_activity=[]
        for drill in drills:
            attempts=[r for r in rows if r["reference"]==drill["text"]]
            if attempts:
                focus_activity.append({"focus":drill["focus"],"attempts":len(attempts),
                    "review_due":latest[drill["text"]]["due"]<=now.isoformat()})
        return {"focus_activity":focus_activity,"history":rows[:20],"due":[r for r in latest.values() if r["due"]<=now.isoformat()][:20],"scope":"text_only_fixed_interval","pronunciation_score":None}
    def clear(self,p):
        with closing(self.connect()) as db,db:
            db.execute("DELETE FROM voice_practice WHERE learner=? AND target=?",(p.learner_id,p.target))
