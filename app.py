import os,re,hmac,math
from datetime import datetime,timezone
from collections import Counter
from flask import Flask,request,jsonify,render_template
from firebase_config import get_db
from firebase_admin import firestore
app=Flask(__name__)
RES=('products','customers','orders')
def now(): return datetime.now(timezone.utc).isoformat()
class Invalid(Exception): pass
class Missing(Exception): pass
@app.before_request
def auth():
    password=os.getenv('APP_PASSWORD','')
    if not password and not os.getenv('VERCEL'): return
    a=request.authorization
    if password and a and hmac.compare_digest(a.username or '',os.getenv('APP_USERNAME','admin')) and hmac.compare_digest(a.password or '',password): return
    return 'Authentication required. Configure APP_PASSWORD for deployment.',401,{'WWW-Authenticate':'Basic realm="BrewCrafts"'}
@app.errorhandler(Invalid)
def bad(e): return jsonify(error=str(e)),400
@app.errorhandler(Missing)
def missing(e): return jsonify(error=str(e)),404
@app.errorhandler(Exception)
def fail(e):
    from werkzeug.exceptions import HTTPException
    if isinstance(e,HTTPException): return jsonify(error=e.description),e.code
    app.logger.exception('Request failed'); return jsonify(error='Database operation failed. Check credentials and server logs.'),503
def string(d,k):
    v=d.get(k,'')
    if not isinstance(v,str) or not v.strip() or len(v)>300: raise Invalid(f'Valid {k} required')
    return v.strip()
def choice(d,k,opts):
    v=string(d,k)
    if v not in opts: raise Invalid(f'Invalid {k}')
    return v
def integer(v,minimum=0):
    if isinstance(v,bool) or not isinstance(v,int) or not minimum<=v<=1000000: raise Invalid('Invalid quantity')
    return v
def validate(c,d):
    if not isinstance(d,dict): raise Invalid('JSON object required')
    if c=='products':
        p=d.get('price');
        if isinstance(p,bool) or not isinstance(p,(int,float)) or not math.isfinite(p) or not 0<p<=100000: raise Invalid('Invalid price')
        return dict(product_name=string(d,'product_name'),category=choice(d,'category',['Hot Coffee','Iced Coffee','Non-Coffee','Pastry','Frappe']),description=string(d,'description'),size=string(d,'size'),price=round(p,2),stock_quantity=integer(d.get('stock_quantity')),status=choice(d,'status',['Active','Inactive']))
    if c=='customers':
        email=string(d,'email'); phone=string(d,'contact_number')
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+',email) or not re.fullmatch(r'[+0-9 ()-]{7,20}',phone): raise Invalid('Invalid email or phone')
        return dict(full_name=string(d,'full_name'),email=email,contact_number=phone,customer_type=choice(d,'customer_type',['Regular','Member']))
    items=d.get('items'); counts=Counter()
    if not isinstance(items,list) or not 1<=len(items)<=50: raise Invalid('Select one or more products')
    for item in items:
        if not isinstance(item,dict): raise Invalid('Invalid item')
        pid=string(item,'product_ref'); counts[pid]+=integer(item.get('quantity'),1)
        if '/' in pid: raise Invalid('Invalid product ID')
    cid=string(d,'customer_ref')
    if '/' in cid: raise Invalid('Invalid customer ID')
    return dict(customer_ref=cid,items=[dict(product_ref=k,quantity=v) for k,v in counts.items()],payment_method=choice(d,'payment_method',['Cash','GCash']),payment_status=choice(d,'payment_status',['Paid','Unpaid']),order_status=choice(d,'order_status',['Pending','Preparing','Completed','Cancelled']))
def serialize(s): return dict(s.to_dict(),id=s.id)
def list_records(c): return [serialize(s) for s in get_db().collection(c).stream()]
def mutate(c,id,data=None,method='POST'):
    db=get_db(); ref=db.collection(c).document(id) if id else db.collection(c).document()
    clean=validate(c,data) if method!='DELETE' else None
    @firestore.transactional
    def run(tx):
        snap=ref.get(transaction=tx); old=snap.to_dict() or {}
        if method!='POST' and not snap.exists: raise Missing('Record not found')
        if method=='POST' and snap.exists: raise Invalid('Record already exists')
        if c!='orders':
            if method=='DELETE':
                for o in db.collection('orders').stream(transaction=tx):
                    x=o.to_dict()
                    if (c=='customers' and x['customer_ref']==ref.id) or (c=='products' and any(i['product_ref']==ref.id for i in x['items'])): raise Invalid('Record is referenced by an order')
                tx.delete(ref); return {'id':ref.id}
            result=dict(clean,created_at=old.get('created_at',now()),updated_at=now()); tx.set(ref,result); return dict(result,id=ref.id)
        previous=Counter({i['product_ref']:i['quantity'] for i in old.get('items',[])}) if old.get('order_status')!='Cancelled' else Counter()
        future=Counter({i['product_ref']:i['quantity'] for i in clean['items']}) if clean and clean['order_status']!='Cancelled' else Counter()
        customer=None
        if clean:
            customer=db.collection('customers').document(clean['customer_ref']).get(transaction=tx)
            if not customer.exists: raise Invalid('Customer not found')
        ids=set(previous)|set(future)|({i['product_ref'] for i in clean['items']} if clean else set()); products={}
        for pid in ids:
            p=db.collection('products').document(pid); s=p.get(transaction=tx)
            if not s.exists: raise Invalid('Product not found')
            products[pid]=(p,s.to_dict())
        for pid,(p,v) in products.items():
            stock=v['stock_quantity']+previous[pid]-future[pid]
            if stock<0 or (future[pid]>previous[pid] and v['status']!='Active'): raise Invalid('Insufficient or inactive stock: '+v['product_name'])
            if previous[pid]!=future[pid]: tx.update(p,{'stock_quantity':stock})
        if method=='DELETE': tx.delete(ref); return {'id':ref.id}
        old_prices={i['product_ref']:i['unit_price'] for i in old.get('items',[])}
        items=[dict(i,product_name=products[i['product_ref']][1]['product_name'],unit_price=old_prices.get(i['product_ref'],products[i['product_ref']][1]['price'])) for i in clean['items']]
        result=dict(clean,items=items,customer_name=customer.to_dict()['full_name'],total_amount=round(sum(i['quantity']*i['unit_price'] for i in items),2),created_at=old.get('created_at',now()),updated_at=now()); tx.set(ref,result); return dict(result,id=ref.id)
    return run(db.transaction())
@app.route('/')
def home(): return render_template('index.html')
@app.route('/api/health')
def health():
    list(get_db().collection('products').limit(1).stream()); return jsonify(status='ok')
@app.route('/api/<c>',methods=['GET','POST'])
@app.route('/api/<c>/<id>',methods=['GET','PUT','DELETE'])
def api(c,id=None):
    if c not in RES: raise Missing('Unknown collection')
    if request.method=='GET':
        if id:
            s=get_db().collection(c).document(id).get()
            if not s.exists: raise Missing('Record not found')
            return jsonify(serialize(s))
        q=request.args.get('q','').lower(); return jsonify([r for r in list_records(c) if q in str(r).lower()])
    r=mutate(c,id,request.get_json(silent=True),request.method); return jsonify(r),201 if request.method=='POST' else 200
if __name__=='__main__': app.run(port=int(os.getenv('PORT','5000')),debug=False)
