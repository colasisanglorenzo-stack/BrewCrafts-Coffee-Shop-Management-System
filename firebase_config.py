import os,json,threading
from pathlib import Path
import firebase_admin
from firebase_admin import credentials,firestore
from dotenv import load_dotenv
BASE=Path(__file__).resolve().parent
load_dotenv(BASE/'.env')
_db=None
_lock=threading.Lock()
def get_db():
    global _db
    with _lock:
        if _db is None:
            try: app=firebase_admin.get_app()
            except ValueError:
                raw=os.getenv('FIREBASE_SERVICE_ACCOUNT')
                key=json.loads(raw) if raw else str(BASE/os.getenv('GOOGLE_APPLICATION_CREDENTIALS','ServiceAccountKey.json'))
                app=firebase_admin.initialize_app(credentials.Certificate(key))
            _db=firestore.client(app)
        return _db
