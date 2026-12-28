import sqlite3
from contextlib import closing
from speaking_loop.characters import CHARACTERS

CHOICES={"shop":("ask_price","ask_size"),"transport":("ask_duration","ask_route"),"daily":("ask_repeat","ask_slowly"),"classroom":("ask_explanation","ask_example"),"restaurant":("ask_menu","ask_recommendation"),"hotel":("ask_towel","ask_directions")}

CHOICES.update({"airport":("ask_gate","ask_boarding"),"hospital":("ask_appointment","confirm_instruction"),"cafe":("order_drink","ask_alternative"),"work":("clarify_deadline","confirm_summary"),"friends":("suggest_meeting","suggest_time"),"phone":("ask_repeat","confirm_number")})

class Journey:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS journey (
            learner TEXT,target TEXT,character TEXT,chapter TEXT,choice TEXT,
            PRIMARY KEY(learner,target,character,chapter))""")
    def state(self,p,character):
        if character not in CHARACTERS:
            raise ValueError("Unknown character")
        with closing(sqlite3.connect(self.path)) as db:
            rows=db.execute("SELECT chapter,choice FROM journey WHERE learner=? AND target=? AND character=? ORDER BY chapter",(p.learner_id,p.target,character)).fetchall()
        return dict(rows)
    def choose(self,p,character,chapter,choice,unlocked):
        self.state(p,character)
        if chapter not in CHOICES or choice not in CHOICES[chapter]:
            raise ValueError("Invalid choice")
        if chapter not in unlocked:
            raise ValueError("Chapter locked")
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO journey VALUES (?,?,?,?,?) ON CONFLICT(learner,target,character,chapter) DO NOTHING",(p.learner_id,p.target,character,chapter,choice))
        return self.state(p,character)
    def clear(self,p):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("DELETE FROM journey WHERE learner=? AND target=?",(p.learner_id,p.target))
