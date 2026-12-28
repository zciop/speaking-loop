import sqlite3
from contextlib import closing
from datetime import datetime,timezone
LIMITS={"free":{"chat":30,"assessment":10,"voice":10},"plus":{"chat":150,"assessment":60,"voice":60},"premium":{"chat":500,"assessment":200,"voice":200}}
class Usage:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS usage_daily (learner TEXT,day TEXT,feature TEXT,count INTEGER,PRIMARY KEY(learner,day,feature))")
    def reserve(self,learner,feature,day=None):
        day=day or datetime.now(timezone.utc).date().isoformat()
        limit=LIMITS["free"][feature]
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("BEGIN IMMEDIATE")
            row=db.execute("SELECT count FROM usage_daily WHERE learner=? AND day=? AND feature=?",(learner,day,feature)).fetchone()
            count=row[0] if row else 0
            if count>=limit:return False
            db.execute("INSERT INTO usage_daily VALUES (?,?,?,1) ON CONFLICT(learner,day,feature) DO UPDATE SET count=count+1",(learner,day,feature))
            return True
    def status(self,learner,day=None):
        day=day or datetime.now(timezone.utc).date().isoformat()
        with closing(sqlite3.connect(self.path)) as db:
            counts=dict(db.execute("SELECT feature,count FROM usage_daily WHERE learner=? AND day=?",(learner,day)))
        return {"plan":"free","day":day,"features":{k:{"used":counts.get(k,0),"limit":v} for k,v in LIMITS["free"].items()},"billing_enabled":False}
