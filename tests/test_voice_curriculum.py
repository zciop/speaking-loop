from datetime import datetime, timezone, timedelta
from speaking_loop.core import Profile
from speaking_loop.goals import Goals
from speaking_loop.voice_practice import VoicePractice

def test_due_voice_review_is_opt_in_and_scoped(tmp_path):
    path=tmp_path/"learning.db"
    p=Profile("a","ko","en")
    other=Profile("b","ko","en")
    store=VoicePractice(path)
    store.record(p,"hello","hello",datetime.now(timezone.utc)-timedelta(days=2))
    assert Goals(path).plan(p)["follow_up"] is None
    assert Goals(path).plan(other,include_voice=True)["follow_up"] is None
    assert Goals(path).plan(p,include_voice=True)["follow_up"]["kind"]=="voice_review"
    store.record(p,"hello","hello")
    assert Goals(path).plan(p,include_voice=True)["follow_up"] is None
