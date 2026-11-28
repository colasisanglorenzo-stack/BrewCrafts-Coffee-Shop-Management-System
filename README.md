# BrewCrafts — Urban Street Café
Flask + Firebase Firestore coffee shop CRUD classroom project. Python 3.11+ recommended. Three linked collections: products, customers, orders. Order items reference product document IDs; orders reference customer IDs. Stock is adjusted transactionally on create, edit, cancellation and deletion. Historical unit prices are retained for existing order items. Deleting referenced products/customers is blocked. Revenue includes only completed paid orders. GCash is recorded manually, not integrated with a payment gateway.

## PyCharm / Windows PowerShell
1. Extract this ZIP and open the BrewCrafts folder in PyCharm. Select a Python 3.11+ virtual environment.
2. Create a Firebase project and enable Cloud Firestore. Publish firestore.rules (direct client access denied; Admin SDK uses IAM).
3. Firebase project settings > Service accounts > Generate new private key. Save as ServiceAccountKey.json in the project root. Never upload the key to GitHub.
4. Run:
```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python init_firestore.py
python seed_data.py --confirm
python app.py
```
Seed is optional and intended for a dedicated test database. It creates 20 fictional records per collection, skipping existing demo IDs. Orders consume demo stock. Open http://127.0.0.1:5000 and check /api/health. If port occupied change PORT in .env.

## Vercel (optional)
Use a private GitHub repository and import it into Vercel. Set FIREBASE_SERVICE_ACCOUNT to the full JSON key content using environment settings (never commit it). Set APP_USERNAME and a strong unique APP_PASSWORD. The app requires HTTP Basic authentication on Vercel; use HTTPS. Redeploy. This classroom app has no multi-user authorization or production payment integration. Use only fictional data. Do not deploy with real customer records. Local access is unauthenticated unless APP_PASSWORD is set.

## Submission
Private repository, invite kidlat14, push source and README but exclude credentials. Submit link on or before Dec 6, 2026 for full timeliness points; official deadline Dec 7.

## API
GET/POST /api/products, /api/customers, /api/orders; GET/PUT/DELETE /api/<collection>/<id>; GET list optionally accepts ?q=search. GET /api/health checks connectivity. Orders require at least one product and an existing customer. Product/customer deletion is blocked while referenced. Deleting an order restores stock unless already cancelled. Stock counts represent sellable units, not ingredients.

## Verification
Run init_firestore.py and confirm collection counts after seeding. Create, view, edit and delete a test customer/product/order. Check stock after order changes and try exceeding available stock. Test filters, invalid email, missing ID, receipt printing and theme toggle. Live Firebase credentials are not provided in the ZIP.
