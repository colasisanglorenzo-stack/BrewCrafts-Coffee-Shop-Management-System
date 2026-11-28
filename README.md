# ☕ BrewCrafts — Coffee Shop Management System

### Urban Street Café | Coffee Business Management

## Project Description

BrewCrafts is a web-based Coffee Shop Management System developed using Python Flask and Firebase Cloud Firestore. It provides a centralized platform for managing coffee products, customer information, orders, inventory, and sales reports.

The system features a modern Urban Street-inspired interface with interactive buttons, animated notifications, custom confirmation dialogs, and responsive layouts designed to simplify coffee shop operations.

## 🌐 Live Website

**Vercel Deployment:**

https://brew-crafts-coffee-shop-management.vercel.app/

**Firestore Health Check:**

https://brew-crafts-coffee-shop-management.vercel.app/api/health

## Project Objectives

- Provide centralized management of coffee shop records.
- Simplify product, customer, and order management.
- Automatically calculate order totals.
- Monitor and automatically update inventory stock.
- Implement complete CRUD operations using Firebase Cloud Firestore.
- Provide an interactive, responsive, and user-friendly interface.
- Maintain accurate records through input validation.

## System Features

- Interactive dashboard
- Coffee product management
- Customer information management
- Order and transaction management
- Inventory monitoring
- Sales reports and printable receipts
- Automatic order total calculation
- Automatic inventory stock deduction and restoration
- Create, Read, Update, and Delete (CRUD) operations
- Individual record viewing
- Search and filtering
- Product card and table views
- Input validation
- Custom animated confirmation dialogs
- Success and error notifications
- Interactive button effects
- Loading indicators
- Dark and light modes
- Responsive desktop, tablet, and mobile interfaces
- Firebase Firestore connection monitoring

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Website structure |
| CSS3 | Interface design and animations |
| JavaScript | Interactive functionality |
| Firebase Cloud Firestore | NoSQL database |
| Firebase Admin SDK | Database integration |
| Python-dotenv | Environment configuration |
| PyCharm | Development environment |
| GitHub | Source code management |
| Vercel | Cloud deployment |

## Database Structure

The system uses three interconnected Firebase Cloud Firestore collections.

### 1. Products Collection

| Field | Description |
|---|---|
| product_name | Coffee or food product name |
| category | Product category |
| description | Product description |
| size | Product serving size |
| price | Selling price |
| stock_quantity | Available inventory |
| status | Active or Inactive |
| created_at | Record creation date |
| updated_at | Last modification date |

### 2. Customers Collection

| Field | Description |
|---|---|
| full_name | Customer's full name |
| email | Customer email address |
| contact_number | Customer contact number |
| customer_type | Regular or Member |
| created_at | Record creation date |
| updated_at | Last modification date |

### 3. Orders Collection

| Field | Description |
|---|---|
| customer_ref | Reference to customer record |
| customer_name | Customer's name |
| items | Ordered products, quantities, and prices |
| total_amount | Automatically calculated order total |
| payment_method | Cash or GCash |
| payment_status | Paid or Unpaid |
| order_status | Pending, Preparing, Completed, or Cancelled |
| created_at | Order creation date |
| updated_at | Last modification date |

## Database Relationships

- One customer can have multiple orders.
- One order can contain multiple products.
- One product can appear in multiple orders.
- Orders automatically update product inventory.
- Referenced products and customers cannot be deleted while associated with existing orders.
- Cancelled orders restore previously deducted stock.
- Deleting an order restores stock unless it has already been cancelled.

## Sample Data

The system includes an optional sample data initialization script containing:

| Collection | Sample Records |
|---|---:|
| Products | 20 |
| Customers | 20 |
| Orders | 20 |
| **Total** | **60** |

The sample records are fictional and intended for academic demonstrations.

## System Interface Design

BrewCrafts uses an Urban Street Café-inspired design featuring:

- Bold typography and coffee-inspired colors
- Interactive navigation
- Animated dashboard components
- Responsive product cards
- Modern confirmation dialogs
- Interactive hover and click effects
- Dark and light themes
- User-friendly forms and tables
- Real-time order total previews

## Project File Structure

    BrewCrafts/
    ├── templates/
    │   └── index.html
    ├── static/
    │   ├── css/
    │   │   └── style.css
    │   └── js/
    │       └── app.js
    ├── app.py
    ├── firebase_config.py
    ├── init_firestore.py
    ├── seed_data.py
    ├── firestore.rules
    ├── requirements.txt
    ├── vercel.json
    ├── .env.example
    ├── .gitignore
    └── README.md

## Local Installation and Setup

### Step 1: Open the Project

Download or clone the GitHub repository and open the project folder in PyCharm.

Python 3.11 or newer is recommended.

### Step 2: Install Dependencies

    python -m pip install -r requirements.txt

### Step 3: Configure Firebase

1. Open Firebase Console.
2. Create or select a Firebase project.
3. Enable Cloud Firestore.
4. Open Project Settings.
5. Select Service Accounts.
6. Generate a new private key.
7. Save the downloaded file as ServiceAccountKey.json inside the local project folder.

### Step 4: Configure Environment Variables

Create the local environment configuration:

    Copy-Item .env.example .env

Configure the following variables:

    GOOGLE_APPLICATION_CREDENTIALS=ServiceAccountKey.json
    PORT=5000

### Step 5: Initialize Firestore

    python init_firestore.py

Expected successful response:

    Firestore connected successfully.

### Step 6: Insert Sample Records

Optional: Run the following command using a dedicated demonstration database:

    python seed_data.py --confirm

### Step 7: Run the Application

    python app.py

Open the local website:

http://127.0.0.1:5000/

## Vercel Deployment

The system is configured for deployment through Vercel using Flask and Firebase Cloud Firestore.

### Configure the Firebase Service Account

Run the following PowerShell command:

    Get-Content -Raw "ServiceAccountKey.json" | ConvertFrom-Json | ConvertTo-Json -Depth 100 -Compress | Set-Clipboard

Open the Vercel project and navigate to:

Settings → Environment Variables

Add the following environment variable:

| Variable | Value |
|---|---|
| FIREBASE_SERVICE_ACCOUNT | Complete Firebase service account JSON |

Save the environment variable and redeploy the application.

### Official Deployment URL

https://brew-crafts-coffee-shop-management.vercel.app/

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/health | Firestore connection check |
| GET | /api/products | Retrieve all products |
| POST | /api/products | Create a product |
| GET | /api/customers | Retrieve all customers |
| POST | /api/customers | Create a customer |
| GET | /api/orders | Retrieve all orders |
| POST | /api/orders | Create an order |
| GET | /api/{collection}/{id} | View an individual record |
| PUT | /api/{collection}/{id} | Update a record |
| DELETE | /api/{collection}/{id} | Delete a record |

## Data Validation and Business Rules

- Required field validation
- Email and contact number validation
- Valid product price and quantity validation
- Customer and product reference validation
- Insufficient stock prevention
- Inactive product ordering restrictions
- Automatic order total calculation
- Historical order price preservation
- Confirmation before record deletion
- Transactional inventory adjustments
- Duplicate form submission prevention

Sales revenue includes completed and paid orders only. GCash payment status is recorded manually and is not connected to a payment gateway.

## Security and Privacy

Firebase credentials are stored securely using environment variables.

The following sensitive files must never be uploaded to GitHub:

- .env
- ServiceAccountKey.json
- Firebase private keys

This version is intended for classroom demonstrations and does not require user authentication. Only fictional customer and transaction records should be used in the public deployment.

## Academic Information

**Course:** Advanced Database

**Program:** Bachelor of Science in Information Technology

**Institution:** Iloilo State University of Fisheries Science and Technology

**Project Type:** Final Practical Activity

**Academic Year:** 2026–2027

## Conclusion

BrewCrafts demonstrates the practical implementation of a modern web-based management system using Python Flask and Firebase Cloud Firestore. It integrates interconnected database collections, CRUD operations, automated inventory management, transaction processing, and responsive interface design into a centralized coffee shop management platform.

---

**BREWCRAFTS — GOOD COFFEE. NO NONSENSE.**

Built for the daily grind.
