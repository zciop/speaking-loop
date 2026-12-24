from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from speaking_loop.core import LANGUAGES, Memory, Profile
import os

app = FastAPI(title="Speaking Loop", version="0.1.0")
DB_PATH = os.environ.get("SPEAKING_LOOP_DB", "speaking-loop.sqlite3")

class Learner(BaseModel):
    learner_id: str = Field(min_length=1, max_length=128)
    native: str = Field(min_length=1, max_length=32)
    target: str

    def profile(self):
        try:
            return Profile(self.learner_id, self.native, self.target)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

class Attempt(Learner):
    skill: str = Field(min_length=1, max_length=128)
    context: str = Field(min_length=1, max_length=128)
    success: bool

@app.get("/health")
def health():
    return {"status": "ok", "mode": "local-prototype"}

@app.get("/languages")
def languages():
    return [{"code": code, "name": name, "focus": focus}
            for code, (name, focus) in LANGUAGES.items()]

@app.post("/attempts")
def attempt(body: Attempt):
    profile = body.profile()
    memory = Memory(DB_PATH)
    try:
        memory.record(profile, body.skill, body.context, body.success)
        return memory.transfer(profile, body.skill)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc
    finally:
        memory.close()

@app.post("/review")
def review(body: Learner):
    profile = body.profile()
    memory = Memory(DB_PATH)
    try:
        return {"skills": memory.review(profile)}
    finally:
        memory.close()
