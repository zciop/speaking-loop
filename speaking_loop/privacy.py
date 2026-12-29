import sqlite3
from contextlib import closing
TABLES=("attempts","assessed_attempts","conversations","journey","enrollments","goals","usage_daily","expression_memory","transfer_trials","voice_practice","culture_review")
def manage(path,learner,delete=False):
    if not learner.strip():
        raise ValueError("Learner required")
    result={}
    with closing(sqlite3.connect(path)) as db,db:
        db.row_factory=sqlite3.Row
        db.execute("BEGIN IMMEDIATE")
        existing={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for table in TABLES:
            if table not in existing:
                continue
            if delete:
                result[table]=db.execute(f"DELETE FROM {table} WHERE learner=?",(learner,)).rowcount
            else:
                result[table]=[dict(r) for r in db.execute(f"SELECT * FROM {table} WHERE learner=?",(learner,))]
    return result
