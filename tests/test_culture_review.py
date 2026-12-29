from datetime import datetime, timezone, timedelta
from speaking_loop.core import Profile
from speaking_loop.culture_review import CultureReview

def test_review_interval_and_isolation(tmp_path):
    store=CultureReview(tmp_path/"db.sqlite")
    p=Profile("a","ko","en")
    now=datetime.now(timezone.utc)
    store.record(p,"hotel","retry",now)
    assert store.due(p,now)[0]["context"]=="hotel"
    assert not store.due(Profile("b","ko","en"),now)
    assert not store.due(Profile("a","ko","ja"),now)
    store.record(p,"hotel","correct",now)
    assert not store.due(p,now)
    assert store.due(p,now+timedelta(days=1))
