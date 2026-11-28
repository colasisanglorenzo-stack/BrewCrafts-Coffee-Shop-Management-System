import argparse
from app import mutate,get_db
MENU=[('Espresso','Hot Coffee',59),('Hot Americano','Hot Coffee',69),('Iced Americano','Iced Coffee',79),('Cappuccino','Hot Coffee',89),('Cafe Latte','Hot Coffee',89),('Spanish Latte','Iced Coffee',109),('Caramel Macchiato','Iced Coffee',119),('Dark Chocolate Mocha','Iced Coffee',119),('Matcha Latte','Non-Coffee',129),('Cookies and Cream','Frappe',139),('Chocolate Croissant','Pastry',65),('Chocolate Chip Cookie','Pastry',45),('Vanilla Latte','Iced Coffee',109),('Cold Brew','Iced Coffee',99),('Hazelnut Latte','Hot Coffee',109),('Strawberry Milk','Non-Coffee',99),('Chocolate Frappe','Frappe',129),('Butter Croissant','Pastry',59),('Blueberry Muffin','Pastry',69),('Flat White','Hot Coffee',99)]
def seed():
    db=get_db()
    def add(c,id,d):
        if not db.collection(c).document(id).get().exists: mutate(c,id,d)
    for i,(n,c,p) in enumerate(MENU,1):
        add('products',f'DEMO-P-{i:02}',dict(product_name=n,category=c,description=f'{n} house selection',size='Regular',price=p,stock_quantity=50,status='Active'))
        add('customers',f'DEMO-C-{i:02}',dict(full_name=f'Demo Customer {i:02}',email=f'customer{i}@example.com',contact_number=f'0000000{i:04}',customer_type='Member' if i%3==0 else 'Regular'))
    for i in range(1,21):
        add('orders',f'DEMO-O-{i:02}',dict(customer_ref=f'DEMO-C-{i:02}',items=[dict(product_ref=f'DEMO-P-{i:02}',quantity=1+i%3)],payment_method='Cash' if i%2 else 'GCash',payment_status='Paid',order_status='Completed'))
    print('Demo seed complete: 20 products, 20 customers, 20 orders (existing IDs skipped).')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--confirm',action='store_true');a=p.parse_args()
    if not a.confirm: p.error('Use a test database and pass --confirm')
    seed()
