# LUXE E-Commerce — Django Project

A full-featured e-commerce website built with:
- **Backend**: Python + Django
- **Database**: SQLite (via Django ORM)
- **Frontend**: HTML5 + CSS3 + JavaScript + jQuery
- **Styling**: Custom CSS with CSS Variables
- **Admin**: Django Admin Panel

---

## Features

- 🛍️ Product catalog with categories & search
- 🔍 Filter by category, price range, sort order
- 🛒 Shopping cart (session-based for guests, user-based for members)
- 💳 Checkout flow with shipping address
- 📦 Order history & tracking
- ⭐ Product reviews & ratings
- ❤️ Wishlist (authenticated users)
- 👤 User registration, login, profile
- 🔐 Django Admin for full management
- 📱 Responsive design

---

## Quick Start

### 1. Clone / Extract the project
```bash
cd ecommerce/
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate      # macOS/Linux
venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Seed sample data (categories + products + admin user)
```bash
python seed_data.py
```
> Creates admin user: **admin / admin123**

### 6. Start the development server
```bash
python manage.py runserver
```

### 7. Open in browser
- **Store**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/

---

## Project Structure

```
ecommerce/
├── manage.py
├── requirements.txt
├── seed_data.py               ← Run once to seed the DB
├── ecommerce/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── store/
    ├── models.py              ← All DB models
    ├── views.py               ← All view logic
    ├── urls.py                ← URL routing
    ├── admin.py               ← Admin config
    ├── context_processors.py  ← Cart count in navbar
    └── templates/store/
        ├── base.html          ← Layout + navbar + footer
        ├── home.html          ← Homepage with hero
        ├── product_list.html  ← Shop / browse page
        ├── product_detail.html
        ├── cart.html          ← Live AJAX cart
        ├── checkout.html
        ├── orders.html
        ├── order_detail.html
        ├── profile.html
        ├── login.html
        └── register.html
```

---

## Models

| Model | Description |
|-------|-------------|
| `Category` | Product categories with icon & slug |
| `Product` | Full product with price, stock, images |
| `Cart` | Tied to user or session |
| `CartItem` | Product + quantity in a cart |
| `Order` | Placed orders with shipping info |
| `OrderItem` | Snapshot of product at purchase time |
| `Review` | User reviews with star ratings |
| `Wishlist` | User saved products |

---

## Tech Stack Details

- **Django 4.x** — MVC framework, ORM, auth, admin
- **SQLite** — Default DB (swap to PostgreSQL for production)
- **jQuery 3.7** — AJAX cart updates, UI interactions
- **Font Awesome 6** — Icons throughout the UI
- **Google Fonts** — Playfair Display + DM Sans
- **CSS Variables** — Consistent design tokens
- **Django Sessions** — Guest cart support
