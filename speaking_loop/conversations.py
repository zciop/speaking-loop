import sqlite3
from contextlib import closing

class Conversations:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY, learner TEXT NOT NULL, target TEXT NOT NULL,
                character TEXT NOT NULL, context TEXT NOT NULL,
                utterance TEXT NOT NULL, reply TEXT NOT NULL)""")

    def history(self,profile,character,context,limit=6):
        with closing(sqlite3.connect(self.path)) as db:
            rows=db.execute("""SELECT utterance,reply FROM conversations
                WHERE learner=? AND target=? AND character=? AND context=?
                ORDER BY id DESC LIMIT ?""",
                (profile.learner_id,profile.target,character,context,max(1,min(limit,12)))).fetchall()
        return [message for user,assistant in reversed(rows)
                for message in ({"role":"user","content":user},{"role":"assistant","content":assistant})]

    def record(self,profile,character,context,utterance,reply):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO conversations (learner,target,character,context,utterance,reply) VALUES (?,?,?,?,?,?)",
                (profile.learner_id,profile.target,character,context,utterance,reply))

    def clear(self,profile):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DELETE FROM conversations WHERE learner=? AND target=?",
                (profile.learner_id,profile.target))

    def relationship(self,profile,character):
        with closing(sqlite3.connect(self.path)) as db:
            count,contexts=db.execute("SELECT COUNT(*),COUNT(DISTINCT context) FROM conversations WHERE learner=? AND target=? AND character=?",(profile.learner_id,profile.target,character)).fetchone()
        return {"conversation_turns":count,"contexts":contexts,"stage":"established" if count>=10 and contexts>=3 else "returning" if count>=3 else "introduced" if count else "new","source":"actual_saved_turns"}
