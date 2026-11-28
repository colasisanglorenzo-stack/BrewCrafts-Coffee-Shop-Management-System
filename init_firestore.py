from firebase_config import get_db
if __name__=='__main__':
    db=get_db()
    for c in ('products','customers','orders'):
        print(c,len(list(db.collection(c).stream())))
    print('Firestore connected successfully.')
