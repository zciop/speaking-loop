from datetime import datetime, timezone, timedelta
from speaking_loop.core import Profile
from speaking_loop.voice_practice import VoicePractice
from speaking_loop.privacy import manage

def test_review_schedule(tmp_path):
    store=VoicePractice(tmp_path/"voice.db")
    p=Profile("a","ko","en")
    now=datetime(2026,1,1,tzinfo=timezone.utc)
    store.record(p,"hello","hello",now)
    assert not store.summary(p,now)["due"]
    assert len(store.summary(p,now+timedelta(days=1))["due"])==1
    store.record(p,"hello","hello",now+timedelta(days=1))
    assert not store.summary(p,now+timedelta(days=1))["due"]
    assert store.summary(p,now)["pronunciation_score"] is None

def test_isolation_and_clear(tmp_path):
    path=tmp_path/"voice.db"
    store=VoicePractice(path)
    a=Profile("a","ko","en")
    b=Profile("b","ko","en")
    c=Profile("a","ko","ja")
    for p in (a,b,c):
        store.record(p,"hello","hello")
    store.clear(a)
    assert not store.summary(a)["history"]
    assert len(store.summary(b)["history"])==1
    assert len(store.summary(c)["history"])==1
    assert len(manage(path,"a")["voice_practice"])==1
    manage(path,"a",True)
    assert not store.summary(c)["history"]
    assert len(store.summary(b)["history"])==1

def test_focus_activity_is_not_a_pronunciation_grade(tmp_path):
    from speaking_loop.pronunciation_guides import guide
    store=VoicePractice(tmp_path/"voice.db")
    p=Profile("a","ko","en")
    drill=guide("en")["drills"][0]
    now=datetime(2026,1,1,tzinfo=timezone.utc)
    store.record(p,drill["text"],"different recognition",now)
    store.record(p,drill["text"],"another recognition",now)
    store.record(p,"unrelated phrase","unrelated phrase",now)
    result=store.summary(p,now+timedelta(days=1))
    assert result["focus_activity"]==[{"focus":drill["focus"],"attempts":2,"review_due":True}]
    assert result["pronunciation_score"] is None

def test_concurrent_records_and_retention(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    store=VoicePractice(tmp_path/"voice.db")
    p=Profile("a","ko","en")
    other=Profile("b","ko","en")
    store.record(other,"private","private")
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(lambda i:store.record(p,"phrase "+str(i),"recognized"),range(220)))
    assert len(store.summary(p)["history"])==20
    assert len(manage(store.path,"a")["voice_practice"])==200
    assert len(store.summary(other)["history"])==1

def test_concurrent_clear_and_record_isolation(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    store=VoicePractice(tmp_path/"voice.db")
    p=Profile("a","ko","en")
    other=Profile("b","ko","en")
    store.record(other,"private","private")
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs=[pool.submit(store.record,p,"hello","hello"),pool.submit(store.clear,p)]
        for job in jobs:
            job.result()
    assert len(store.summary(p)["history"]) in (0,1)
    assert len(store.summary(other)["history"])==1
