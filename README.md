# 🛒 ShopSphere – Enterprise Full-Stack E-Commerce Platform

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-blue?style=for-the-badge&logo=github)](https://adityakasara.github.io/ShopSphere_Ecommerce/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.128-009688.svg?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg?style=for-the-badge&logo=Python&logoColor=white)](https://python.org)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED.svg?style=for-the-badge&logo=Docker&logoColor=white)](https://docker.com)
[![CI Tests](https://img.shields.io/badge/Tests-Pytest%20Passing-success?style=for-the-badge&logo=pytest)](https://github.com/Adityakasara/ShopSphere_Ecommerce/actions)

**ShopSphere** is an enterprise-grade full-stack e-commerce web platform engineered with **FastAPI**, **SQLAlchemy**, **Pydantic v2**, and a **glassmorphic dark-themed single-page frontend**. It features comprehensive REST APIs, JWT authentication with refresh token rotation, RBAC authorization (Customer / Admin), product catalog with multi-category filtering, shopping cart, wishlist, customer review system, order processing with simulated Razorpay payment gateway integration, and an administrative control panel.

---

## 🌟 Live Demo

🔗 **Interactive Frontend Live Demo:** [https://adityakasara.github.io/ShopSphere_Ecommerce/](https://adityakasara.github.io/ShopSphere_Ecommerce/)

---

## ⚡ Core Features

### 🛍️ Customer Experience
- **Dynamic Catalog & Instant Search**: Real-time product search, category chips filter, and sorting (Price Low-High, Price High-Low, Newest).
- **Glassmorphic Modal Views**: Detailed product specification modals with high-definition gallery images, stock status, and customer reviews.
- **Cart & Wishlist Management**: Live badge counters, quantity increment/decrement, and subtotal calculation.
- **Checkout & Payment Simulation**: Modal checkout with delivery address form and simulated **Razorpay** payment gateway verification.
- **Customer Reviews & Ratings**: Submit star ratings (1-5★) and verified purchase reviews.
- **Profile & Order Tracking**: View user profile, order history, timestamps, itemized receipts, and order statuses.

### 🛡️ Security & Authentication
- **JWT Authentication**: Secure stateless tokens with automated background refresh token rotation.
- **Password Hashing**: Cryptographically secure hashing via `bcrypt` / `passlib`.
- **Role-Based Access Control (RBAC)**: Distinct permissions for `ROLE_CUSTOMER` and `ROLE_ADMIN`.

### 👑 Admin Management
- **Catalog Management**: Add new products, assign categories, set prices and inventory stock.
- **Category Creator**: Define and publish new catalog categories.
- **System Metrics**: Real-time platform oversight and management.

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| **Backend Framework** | [FastAPI](https://fastapi.tiangolo.com/) (Python 3.10+) |
| **ORM & Database** | [SQLAlchemy 2.0](https://www.sqlalchemy.org/) (SQLite / MySQL / PostgreSQL) |
| **Validation & Schema** | [Pydantic v2](https://docs.pydantic.dev/) |
| **Security & Auth** | Python-Jose, Passlib, Bcrypt, OAuth2 JWT |
| **Testing** | Pytest, HTTPX TestClient |
| **Frontend** | Vanilla HTML5, Modern CSS (Glassmorphic Design Tokens), Vanilla ES6 JavaScript |
| **Containerization** | Docker, Docker Compose |
| **Deployment** | GitHub Actions & GitHub Pages |

---

## 🚀 Quickstart & Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Adityakasara/ShopSphere_Ecommerce.git
cd ShopSphere_Ecommerce
```

### 2. Create and Activate Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Seed Database with Catalog Data
```bash
python seed_db.py
```

### 5. Start FastAPI Development Server
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```
- Open Store Frontend: **[http://localhost:8000](http://localhost:8000)**
- Interactive Swagger API Documentation: **[http://localhost:8000/docs](http://localhost:8000/docs)**
- Alternative ReDoc API Documentation: **[http://localhost:8000/redoc](http://localhost:8000/redoc)**

---

## 🐳 Docker Deployment

Run the complete stack with Docker & Docker Compose:

```bash
docker-compose up --build
```
The application will be accessible at `http://localhost:8000` backed by MySQL 8.0.

---

## 🧪 Running the Test Suite

Execute the automated test suite covering authentication, user roles, catalog, cart, and order workflows:

```bash
PYTHONPATH=. pytest tests/ -v
```

---

## 📚 API Endpoints Reference

| Method | Endpoint | Description | Auth Required |
|---|---|---|---|
| `POST` | `/auth/register` | Register new customer or admin account | Public |
| `POST` | `/auth/login` | Authenticate and obtain JWT access & refresh tokens | Public |
| `POST` | `/auth/refresh` | Rotate and issue new access token | Public |
| `POST` | `/auth/logout` | Revoke session | Token |
| `GET` | `/products` | List catalog items with pagination, search, sorting | Public |
| `GET` | `/products/{id}` | Get product details by ID | Public |
| `POST` | `/products` | Create product specification | Admin |
| `GET` | `/categories` | List all catalog categories | Public |
| `POST` | `/categories` | Create new category | Admin |
| `GET` | `/cart` | Retrieve current user's shopping cart | Customer |
| `POST` | `/cart/add` | Add item to cart | Customer |
| `PUT` | `/cart/update` | Update item quantity | Customer |
| `DELETE` | `/cart/remove` | Remove item from cart | Customer |
| `POST` | `/orders` | Place new order and simulate payment | Customer |
| `GET` | `/orders` | View user order history | Customer |
| `GET` | `/wishlist` | View user wishlist items | Customer |
| `POST` | `/wishlist/{productId}` | Toggle item in wishlist | Customer |
| `POST` | `/reviews/{productId}` | Submit product rating & review | Customer |
| `GET` | `/users/me` | Get current authenticated user profile | Token |

---

## 📄 License & Attribution

Crafted for modern enterprise e-commerce applications. Open source under the MIT License.
