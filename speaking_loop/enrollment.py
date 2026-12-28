import sqlite3
from contextlib import closing
from speaking_loop.core import Profile,LANGUAGES
from speaking_loop.evidence import Evidence

class Enrollment:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS enrollments (learner TEXT,target TEXT,PRIMARY KEY(learner,target))")
    def set(self,p,active):
        with closing(sqlite3.connect(self.path)) as db,db:
            if active:
                db.execute("INSERT OR IGNORE INTO enrollments VALUES (?,?)",(p.learner_id,p.target))
            else:
                db.execute("DELETE FROM enrollments WHERE learner=? AND target=?",(p.learner_id,p.target))
    def dashboard(self,p):
        with closing(sqlite3.connect(self.path)) as db:
            targets=[r[0] for r in db.execute("SELECT target FROM enrollments WHERE learner=? ORDER BY target",(p.learner_id,))]
        evidence=Evidence(self.path)
        result=[]
        for target in targets:
            summary=evidence.summary(Profile(p.learner_id,p.native,target))
            skills=summary["skills"]
            result.append({"target":target,"name":LANGUAGES[target][0],"review_due":sum(s["review_due"] for s in skills),"transferred_skills":sum(s["transfer_observed"] for s in skills),"assessed_skills":len(skills)})
        return {"languages":result,"source":"provisional_model_evidence"}
