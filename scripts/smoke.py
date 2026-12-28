import json,urllib.request,urllib.error,secrets
BASE="http://127.0.0.1:3000/backend/"
def call(path,body=None,token=None,expected=200):
    headers={"Content-Type":"application/json"}
    if token: headers["Authorization"]="Bearer "+token
    req=urllib.request.Request(BASE+path,data=None if body is None else json.dumps(body).encode(),headers=headers)
    try:
        with urllib.request.urlopen(req,timeout=20) as r:
            assert r.status==expected,(path,r.status)
            return json.load(r)
    except urllib.error.HTTPError as e:
        assert e.code==expected,(path,e.code,e.read())
        return {}
assert call("health")["status"]=="ok"
creds={"username":"smoke-"+secrets.token_hex(5),"password":secrets.token_urlsafe(24)}
call("auth/register",creds)
login=call("auth/login",creds)
t=login["token"]
p={"learner_id":login["learner_id"],"native":"ko","target":"ja"}
call("review",p,expected=401)
call("review",{**p,"learner_id":"other"},t,403)
call("enrollments",{**p,"active":True},t)
call("goals",{**p,"goal":"travel","level":"starter","minutes":10},t)
assert call("challenges/ja/restaurant/starter",token=t)["example"]
assert call("chat",{**p,"character":"tutor","context":"restaurant","utterance":"こんにちは"},t)["is_simulated"]
assert call("account/usage",token=t)["features"]["chat"]["used"]==1
call("auth/logout",{},t)
call("review",p,t,401)
print("Authenticated compose smoke passed (fixture model only)")
