from dataclasses import dataclass
from datetime import datetime, timezone
import sqlite3

LANGUAGES = {
 "vi": ("Vietnamese", ("tones","pronouns","register")),
 "th": ("Thai", ("tones","script","politeness")),
    "es": ("Spanish", ("gender", "verb_conjugation", "stress")),
    "fr": ("French", ("gender", "liaison", "register")),
    "de": ("German", ("case", "word_order", "register")),
    "ko": ("Korean", ("register", "particles")),
    "en": ("English", ("stress", "pragmatics")),
    "ja": ("Japanese", ("honorifics", "particles", "pitch")),
    "zh-Hans": ("Mandarin (Simplified)", ("tones", "word_order")),
    "zh-Hant": ("Mandarin (Traditional)", ("tones", "word_order")),
}

@dataclass(frozen=True)
class Profile:
    learner_id: str
    native: str
    target: str

    def __post_init__(self):
        if not self.learner_id.strip() or not self.native.strip():
            raise ValueError("Learner and native language required")
        if self.target not in LANGUAGES:
            raise ValueError("Unsupported target language")

class Memory:
    def __init__(self, path=":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute("""CREATE TABLE IF NOT EXISTS attempts (
            learner TEXT, target TEXT, skill TEXT, context TEXT,
            success INTEGER, created TEXT)""")

    def record(self, profile, skill, context, success):
        if not skill.strip() or not context.strip() or type(success) is not bool:
            raise ValueError("Invalid evidence")
        with self.db:
            self.db.execute("INSERT INTO attempts VALUES (?,?,?,?,?,?)",
                (profile.learner_id, profile.target, skill, context,
                 int(success), datetime.now(timezone.utc).isoformat()))

    def transfer(self, profile, skill):
        rows = self.db.execute(
            "SELECT context, success FROM attempts WHERE learner=? AND target=? AND skill=? ORDER BY rowid",
            (profile.learner_id, profile.target, skill)).fetchall()
        latest = dict(rows)
        successful = sum(latest.values())
        return {"contexts": len(latest), "successful_contexts": successful,
                "transfer_observed": successful >= 2,
                "assessment": "prototype evidence, not proficiency score"}

    def review(self, profile):
        rows = self.db.execute(
            "SELECT skill, context, success FROM attempts WHERE learner=? AND target=? ORDER BY rowid",
            (profile.learner_id, profile.target)).fetchall()
        latest = {(skill, context): success for skill, context, success in rows}
        return sorted({skill for (skill, _), success in latest.items() if not success})

    def close(self):
        self.db.close()
