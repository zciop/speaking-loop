import sqlite3
from contextlib import closing
from datetime import datetime, timezone, timedelta
import json
import hashlib
import unicodedata

class Evidence:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS assessed_attempts (
            id INTEGER PRIMARY KEY, learner TEXT, target TEXT, skill TEXT,
            context TEXT, outcome TEXT, errors TEXT, created TEXT)""")
            db.execute("BEGIN IMMEDIATE")
            if 'answer_key' not in {row[1] for row in db.execute('PRAGMA table_info(assessed_attempts)')}:
                db.execute('ALTER TABLE assessed_attempts ADD COLUMN answer_key TEXT')
            db.execute('CREATE UNIQUE INDEX IF NOT EXISTS evidence_answer_unique ON assessed_attempts(learner,target,skill,context,answer_key)')

    @staticmethod
    def answer_key(utterance,now):
        return hashlib.sha256(' '.join(unicodedata.normalize('NFC',utterance).split()).encode()).hexdigest()+':'+now.date().isoformat()

    def already_recorded(self,profile,skill,context,utterance,now=None):
        now=now or datetime.now(timezone.utc)
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute('SELECT 1 FROM assessed_attempts WHERE learner=? AND target=? AND skill=? AND context=? AND answer_key=?',(profile.learner_id,profile.target,skill,context,self.answer_key(utterance,now))).fetchone() is not None

    def record(self,profile,skill,context,result,now=None,utterance=None):
        if result.outcome=="uncertain":
            return False
        now=now or datetime.now(timezone.utc)
        with closing(sqlite3.connect(self.path)) as db, db:
            key=None if utterance is None else self.answer_key(utterance,now)
            cursor=db.execute("INSERT OR IGNORE INTO assessed_attempts (learner,target,skill,context,outcome,errors,created,answer_key) VALUES (?,?,?,?,?,?,?,?)",
                (profile.learner_id,profile.target,skill,context,result.outcome,json.dumps(result.errors),now.isoformat(),key))
            return cursor.rowcount==1

    def summary(self,profile,now=None):
        now=now or datetime.now(timezone.utc)
        with closing(sqlite3.connect(self.path)) as db:
            rows=db.execute("SELECT skill,context,outcome,errors,created FROM assessed_attempts WHERE learner=? AND target=? ORDER BY id",
                (profile.learner_id,profile.target)).fetchall()
        latest={}
        errors={}
        streak={}
        for skill,context,outcome,raw,created in rows:
            latest[skill,context]=outcome
            for error in set(json.loads(raw)):
                errors[error]=errors.get(error,0)+1
            count=streak.get(skill,(0,created))[0]
            streak[skill]=(count+1 if outcome=="demonstrated" else 0,created)
        skills=[]
        for skill,(count,created) in sorted(streak.items()):
            successful=sorted(c for (s,c),outcome in latest.items() if s==skill and outcome=="demonstrated")
            contexts=len(successful)
            interval=[0,1,3,7,14,30][min(count,5)]
            due=datetime.fromisoformat(created)+timedelta(days=interval)
            skills.append({"skill":skill,"successful_contexts":contexts,"demonstrated_contexts":successful,"practice_needed_contexts":sorted(c for (s,c),outcome in latest.items() if s==skill and outcome=="needs_practice"),"transfer_observed":contexts>=2,"due_at":due.isoformat(),"review_due":due<=now})
        return {"skills":skills,"repeated_errors":{k:v for k,v in errors.items() if v>=2},"source":"model_assessment_unvalidated"}
