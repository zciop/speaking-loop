import hashlib,hmac,secrets,sqlite3,time
from contextlib import closing
class Auth:
    def __init__(self,path):
        self.path=path
        with closing(sqlite3.connect(path)) as db,db:
            db.execute("CREATE TABLE IF NOT EXISTS accounts (id TEXT PRIMARY KEY, username TEXT UNIQUE, salt TEXT, digest TEXT)")
            db.execute("CREATE TABLE IF NOT EXISTS sessions (digest TEXT PRIMARY KEY, learner TEXT, expires INTEGER)")
    @staticmethod
    def hash_password(password,salt):
        return hashlib.scrypt(password.encode(),salt=bytes.fromhex(salt),n=16384,r=8,p=1).hex()
    def register(self,username,password):
        username=username.strip().casefold()
        if not 3<=len(username)<=80 or not 12<=len(password)<=128:
            raise ValueError("Invalid credentials")
        salt=secrets.token_hex(16)
        learner=secrets.token_hex(16)
        try:
            with closing(sqlite3.connect(self.path)) as db,db:
                db.execute("INSERT INTO accounts VALUES (?,?,?,?)",(learner,username,salt,self.hash_password(password,salt)))
        except sqlite3.IntegrityError as exc:
            raise ValueError("Account unavailable") from exc
        return learner
    def login(self,username,password):
        if len(password)>128: raise ValueError("Invalid credentials")
        with closing(sqlite3.connect(self.path)) as db,db:
            row=db.execute("SELECT id,salt,digest FROM accounts WHERE username=?",(username.strip().casefold(),)).fetchone()
            actual=self.hash_password(password,row[1] if row else "00"*16)
            if not row or not hmac.compare_digest(actual,row[2]): raise ValueError("Invalid credentials")
            token=secrets.token_urlsafe(32)
            db.execute("INSERT INTO sessions VALUES (?,?,?)",(self.digest(token),row[0],int(time.time())+86400))
            return token,row[0]
    @staticmethod
    def digest(token):
        return hashlib.sha256(token.encode()).hexdigest()
    def resolve(self,token):
        with closing(sqlite3.connect(self.path)) as db:
            row=db.execute("SELECT learner FROM sessions WHERE digest=? AND expires>?",(self.digest(token),int(time.time()))).fetchone()
            return row[0] if row else None
    def logout(self,token):
        with closing(sqlite3.connect(self.path)) as db,db:
            db.execute("DELETE FROM sessions WHERE digest=?",(self.digest(token),))
