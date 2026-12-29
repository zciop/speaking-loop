from fastapi.testclient import TestClient
from speaking_loop import api

def test_voice_practice_account_boundary(tmp_path,monkeypatch):
    monkeypatch.setattr(api,"DB_PATH",str(tmp_path/"api.db"))
    monkeypatch.setenv("SPEAKING_LOOP_AUTH","required")
    client=TestClient(api.app)
    def account(name):
        credentials={"username":name,"password":"long-test-password-123"}
        assert client.post("/auth/register",json=credentials).status_code==200
        response=client.post("/auth/login",json=credentials)
        assert response.status_code==200
        data=response.json()
        return {"Authorization":"Bearer "+data["token"]},{"learner_id":data["learner_id"],"native":"ko","target":"en"}
    a,p=account("voice-user-a")
    b,q=account("voice-user-b")
    base="/voice/practice/"
    assert client.post(base+"history",json=p).status_code==401
    assert client.post(base+"record",headers=a,json={**p,"reference":"hello","transcript":"hello"}).status_code==200
    for action in ("history","clear","record"):
        body={**p,"reference":"hello","transcript":"hello"}
        assert client.post(base+action,headers=b,json=body).status_code==403
    assert client.post(base+"history",headers=b,json=q).json()["history"]==[]
    assert len(client.post(base+"history",headers=a,json=p).json()["history"])==1
    assert client.post(base+"clear",headers=a,json=p).json()["cleared"] is True
    assert client.post(base+"history",headers=a,json=p).json()["history"]==[]

def test_voice_practice_requires_account_even_in_local_mode(tmp_path,monkeypatch):
    monkeypatch.setattr(api,"DB_PATH",str(tmp_path/"api.db"))
    monkeypatch.delenv("SPEAKING_LOOP_AUTH",raising=False)
    client=TestClient(api.app)
    assert client.post("/voice/practice/history",json={"learner_id":"local","native":"ko","target":"en"}).status_code==401
