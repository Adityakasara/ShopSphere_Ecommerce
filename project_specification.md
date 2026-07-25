# ShopSphere – Enterprise E-Commerce Backend System
## Project Specification & Development Roadmap

ShopSphere is a production-ready, enterprise-grade e-commerce backend built with **Java 21** and **Spring Boot 3**. The system is designed to handle user authentication, product catalog browsing, cart operations, order processing, and simulated payment integrations. It serves as a benchmark project that demonstrates advanced backend engineering practices like Stateless JWT Authentication, Role-Based Access Control (RBAC), Global Exception Handling, transactional data management, pagination/sorting, and database integrity.

---

## 1. System Architecture

ShopSphere follows a clean, decoupled **Layered Architecture (N-Tier)**. This ensures separation of concerns, testability, and maintainability.

```
       ┌────────────────────────────────────────────────────────┐
       │                       Client / API                     │
       └───────────────────────────┬────────────────────────────┘
                                   │ HTTP Request (REST / JSON)
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │                      Spring Security                   │
       │     (JWT Auth, BCrypt Hashing, Role-Based Security)    │
       └───────────────────────────┬────────────────────────────┘
                                   │ Delegated Authentication
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │              Presentation Layer (Controllers)          │
       │   - Handles incoming HTTP requests                     │
       │   - DTO Validation & Binding                           │
       │   - Triggers Service methods                           │
       └───────────────────────────┬────────────────────────────┘
                                   │ DTO Transfer
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │               Business Layer (Services)                │
       │   - Implements business logic                          │
       │   - Manages Transaction boundaries (@Transactional)    │
       │   - Coordinates multiple repositories                  │
       └───────────────────────────┬────────────────────────────┘
                                   │ Domain Entities
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │           Data Access Layer (Repositories)            │
       │   - Abstracted database queries (Spring Data JPA)      │
       │   - Custom JPQL/Native query execution                 │
       └───────────────────────────┬────────────────────────────┘
                                   │ SQL (Hibernate)
                                   ▼
       ┌────────────────────────────────────────────────────────┐
       │                   MySQL Database                       │
       └────────────────────────────────────────────────────────┘
```

---

## 2. Tech Stack & Dependencies

| Technology | Version | Purpose |
| :--- | :--- | :--- |
| **Java** | 21 (LTS) | Core programming language leveraging modern syntax (Records, Pattern Matching) |
| **Spring Boot** | 3.3.x | Application bootstrapping and auto-configuration framework |
| **Spring Data JPA** | 3.3.x | Object-Relational Mapping (Hibernate) and repository abstraction |
| **Spring Security** | 6.x | Security framework for JWT filters, password encoding, and RBAC |
| **JSON Web Token**| 0.12.x | JJWT library for stateless token generation, signing, and verification |
| **MySQL** | 8.0 | Primary relational database for transaction safety |
| **Maven** | 3.9+ | Build and dependency management tool |
| **Lombok** | 1.18.x | Boilerplate code reduction (getters, setters, builders, loggers) |
| **Swagger/OpenAPI**| 2.5.0 | Interactive REST API documentation (Swagger UI) |
| **JUnit 5** | 5.10.x | Unit and integration testing framework |
| **Mockito** | 5.11.x | Mocking framework for isolated Service layer unit testing |
| **Docker** | Optional | Containerization of MySQL and Spring Boot app |
| **Redis** | Optional | Session management and product catalog caching |

---

## 3. Database Design

### Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    USERS ||--o| CART : "owns (1:1)"
    USERS ||--o{ ORDERS : "places (1:N)"
    USERS ||--o{ WISHLIST : "adds (1:N)"
    USERS ||--o{ REVIEWS : "writes (1:N)"
    USERS }|--|{ ROLES : "assigned (N:M)"
    
    CART ||--o{ CART_ITEMS : "contains (1:N)"
    PRODUCTS ||--o{ CART_ITEMS : "added_to (1:N)"
    
    ORDERS ||--o{ ORDER_ITEMS : "contains (1:N)"
    PRODUCTS ||--o{ ORDER_ITEMS : "bought_in (1:N)"
    ORDERS ||--o| PAYMENTS : "settled_by (1:1)"
    
    CATEGORIES ||--o{ PRODUCTS : "classifies (1:N)"
    PRODUCTS ||--o{ PRODUCT_IMAGES : "has (1:N)"
    PRODUCTS ||--o{ WISHLIST : "added_to (1:N)"
    PRODUCTS ||--o{ REVIEWS : "evaluated_by (1:N)"
```

### Table Definitions

#### 1. `users`
Tracks user accounts, credentials, and contact profiles.
- `id` (BIGINT, PK, Auto Increment)
- `username` (VARCHAR(50), Unique, Not Null)
- `email` (VARCHAR(100), Unique, Not Null)
- `password` (VARCHAR(255), Not Null)
- `first_name` (VARCHAR(50))
- `last_name` (VARCHAR(50))
- `phone` (VARCHAR(20))
- `profile_picture_url` (VARCHAR(255))
- `created_at` (TIMESTAMP, Default CURRENT_TIMESTAMP)
- `updated_at` (TIMESTAMP, Default CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP)

#### 2. `roles`
Enumerates available permissions groups (`ROLE_ADMIN`, `ROLE_CUSTOMER`).
- `id` (BIGINT, PK, Auto Increment)
- `name` (VARCHAR(20), Unique, Not Null)

#### 3. `user_roles`
Join table establishing the Many-to-Many mapping of users to roles.
- `user_id` (BIGINT, FK -> `users.id`, Composite PK)
- `role_id` (BIGINT, FK -> `roles.id`, Composite PK)

#### 4. `categories`
Organizes the catalog into product groups.
- `id` (BIGINT, PK, Auto Increment)
- `name` (VARCHAR(100), Unique, Not Null)
- `description` (TEXT)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### 5. `products`
Stores individual catalog items.
- `id` (BIGINT, PK, Auto Increment)
- `name` (VARCHAR(150), Not Null)
- `description` (TEXT)
- `price` (DECIMAL(10,2), Not Null)
- `stock` (INT, Not Null)
- `category_id` (BIGINT, FK -> `categories.id`)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### 6. `product_images`
Supports multiple photos per product.
- `id` (BIGINT, PK, Auto Increment)
- `product_id` (BIGINT, FK -> `products.id`)
- `image_url` (VARCHAR(255), Not Null)
- `is_primary` (BOOLEAN, Default false)

#### 7. `cart`
Shopping cart instance owned by a user.
- `id` (BIGINT, PK, Auto Increment)
- `user_id` (BIGINT, FK -> `users.id`, Unique, Not Null)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### 8. `cart_items`
Individual products in a user's cart.
- `id` (BIGINT, PK, Auto Increment)
- `cart_id` (BIGINT, FK -> `cart.id`, Not Null)
- `product_id` (BIGINT, FK -> `products.id`, Not Null)
- `quantity` (INT, Not Null)
- *Unique Constraint:* `(cart_id, product_id)`

#### 9. `orders`
Represents customer checkouts and processing states.
- `id` (BIGINT, PK, Auto Increment)
- `user_id` (BIGINT, FK -> `users.id`, Not Null)
- `total_price` (DECIMAL(10,2), Not Null)
- `order_status` (VARCHAR(20), Not Null) -- e.g., PENDING, PLACED, SHIPPED, DELIVERED, CANCELLED
- `payment_status` (VARCHAR(20), Not Null) -- e.g., PENDING, COMPLETED, FAILED, REFUNDED
- `shipping_address` (TEXT, Not Null)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)

#### 10. `order_items`
Snapshots the price and quantity of products purchased.
- `id` (BIGINT, PK, Auto Increment)
- `order_id` (BIGINT, FK -> `orders.id`, Not Null)
- `product_id` (BIGINT, FK -> `products.id`, Not Null)
- `quantity` (INT, Not Null)
- `price` (DECIMAL(10,2), Not Null) -- Captures historical price at the instant of order

#### 11. `payments`
Maintains payment simulation data.
- `id` (BIGINT, PK, Auto Increment)
- `order_id` (BIGINT, FK -> `orders.id`, Unique, Not Null)
- `payment_method` (VARCHAR(30), Not Null) -- COD, RAZORPAY
- `transaction_id` (VARCHAR(100))
- `payment_status` (VARCHAR(20), Not Null) -- PENDING, COMPLETED, FAILED
- `amount` (DECIMAL(10,2), Not Null)
- `created_at` (TIMESTAMP)

#### 12. `wishlist`
Holds bookmarked items for customer profiles.
- `id` (BIGINT, PK, Auto Increment)
- `user_id` (BIGINT, FK -> `users.id`, Not Null)
- `product_id` (BIGINT, FK -> `products.id`, Not Null)
- *Unique Constraint:* `(user_id, product_id)`
- `created_at` (TIMESTAMP)

#### 13. `reviews`
Tracks customer reviews and numerical ratings for catalog products.
- `id` (BIGINT, PK, Auto Increment)
- `user_id` (BIGINT, FK -> `users.id`, Not Null)
- `product_id` (BIGINT, FK -> `products.id`, Not Null)
- `rating` (INT, Not Null) -- Constrained to 1-5
- `comment` (TEXT)
- `created_at` (TIMESTAMP)
- `updated_at` (TIMESTAMP)
- *Unique Constraint:* `(user_id, product_id)` (Allows 1 review per product per user)

---

## 4. REST API Endpoint Catalog

All API requests and responses will be formatted in JSON. Protected endpoints require a Bearer token passed in the `Authorization` header (`Authorization: Bearer <JWT>`).

### Module 1 & 2: Authentication & Profile
- `POST /auth/register` (Public) - Register a new customer account.
- `POST /auth/login` (Public) - Login and receive JWT accessToken, refreshToken, expiration, and user roles.
- `POST /auth/logout` (Authenticated) - Invalidate active session/token.
- `POST /auth/refresh` (Public) - Issue a new JWT accessToken using a valid refreshToken.
- `GET /users/profile` (Authenticated) - Get current user profile detail.
- `PUT /users/profile` (Authenticated) - Update personal data.
- `DELETE /users/profile` (Authenticated) - Self-deactivate account.

### Module 4: Category Management
- `GET /categories` (Public) - List all available categories.
- `POST /categories` (Admin) - Create a new category.
- `PUT /categories/{id}` (Admin) - Update category details.
- `DELETE /categories/{id}` (Admin) - Safely delete category.

### Module 5: Product Management
- `GET /products` (Public) - Browse products with support for pagination (`page`, `size`), sorting (`sortBy`, `sortOrder`), and filter by `categoryId`.
- `GET /products/{id}` (Public) - Fetch detailed view of a product by ID (including primary/secondary image URLs).
- `POST /products` (Admin) - Add a new product to the catalog.
- `PUT /products/{id}` (Admin) - Update product specifications, pricing, or stock.
- `DELETE /products/{id}` (Admin) - Delete a product from catalog.

### Module 6: Shopping Cart
- `GET /cart` (Authenticated) - Fetch items in active cart along with dynamic subtotals and total calculation.
- `POST /cart/add` (Authenticated) - Add a product to the cart or increment quantity if already exists.
- `PUT /cart/update` (Authenticated) - Update quantity of an item in the cart.
- `DELETE /cart/remove` (Authenticated) - Remove a product from the cart.

### Module 7 & 8: Order Management & Payment
- `POST /orders` (Authenticated) - Place order based on current cart items (includes shipping address & payment method). Transition cart items to order items and update product stock.
- `GET /orders` (Authenticated/Admin) - Customer retrieves personal order history; Admin retrieves all orders.
- `GET /orders/{id}` (Authenticated/Admin) - Retrieve detailed order summary and payment/shipping status.
- `PUT /orders/{id}/cancel` (Authenticated) - Cancel order if status is `PENDING` or `PLACED`. Restores product stock.

### Module 9: Wishlist
- `GET /wishlist` (Authenticated) - Fetch customer wishlist items.
- `POST /wishlist` (Authenticated) - Add product to wishlist.
- `DELETE /wishlist/{productId}` (Authenticated) - Remove item from wishlist.

### Module 10: Reviews & Ratings
- `GET /products/{productId}/reviews` (Public) - Retrieve all reviews and calculation of average rating for a product.
- `POST /reviews` (Authenticated) - Submit rating (1-5) and feedback comment.
- `PUT /reviews/{id}` (Authenticated) - Edit review comment/rating.
- `DELETE /reviews/{id}` (Authenticated) - Remove review.

### Module 11: Admin Dashboard (Protected - Admin Only)
- `GET /admin/dashboard/stats` - Fetch total users, total orders, total revenue, and total products.
- `GET /admin/dashboard/recent-orders` - Fetch list of recent orders for quick fulfillment view.

---

## 5. Security & Exception Handling Design

### Spring Security Filter Chain
1. **CorsFilter**: Allows configurations for frontend cross-origin requests.
2. **JwtAuthenticationFilter**: Intercepts requests, validates the `Authorization: Bearer <JWT>` header, extracts user details, and sets the Security Context.
3. **UsernamePasswordAuthenticationFilter**: Handles username/password verification.
4. **Access Control**: Configured on endpoints using Spring Boot Method Security (`@PreAuthorize`) or Filter Chain Request Matchers.

### Error Resolution System (Global Exception Handler)
All runtime exceptions are captured using a `@RestControllerAdvice` class which standardizes responses into a clean API error JSON format:
```json
{
  "timestamp": "2026-07-26T04:30:00Z",
  "status": 404,
  "error": "Not Found",
  "message": "Product with ID 24 not found.",
  "path": "/products/24"
}
```

#### Custom Exceptions to Implement:
- `ResourceNotFoundException` (Base for UserNotFoundException, ProductNotFoundException, etc.)
- `UnauthorizedException` (Throws on invalid operations or token validation failure)
- `InsufficientStockException` (Throws when cart checkout quantity exceeds inventory)
- `BadRequestException` (Throws for validation mismatches or duplicate entities)

---

## 6. Implementation Milestones

```
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 1: Infrastructure & Authentication (Milestone 1)                  │
├────────────────────────────────────────────────────────────────────────┤
│ ◽ Initialize Spring Boot project & configuration.                      │
│ ◽ Design Database Schemas & Create JPA Entities (User, Role).          │
│ ◽ Setup Spring Security, BCrypt, JWT Generation/Validation.            │
│ ◽ Develop Register, Login, Refresh Token APIs & Unit Tests.            │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 2: Category & Product Catalog (Milestone 2)                       │
├────────────────────────────────────────────────────────────────────────┤
│ ◽ Develop Category and Product Entities & Repositories.               │
│ ◽ Support pagination, sorting, search, and category filter APIs.      │
│ ◽ Implement RBAC: Users browse, Admin modifies categories & products.  │
│ ◽ Write Service level tests using JUnit 5 & Mockito.                  │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 3: Shopping Cart & Order Processing (Milestone 3)                │
├────────────────────────────────────────────────────────────────────────┤
│ ◽ Build Shopping Cart & CartItems logic (calculate subtotal/total).    │
│ ◽ Write transactional logic for Checkout (Cart to Order transition).  │
│ ◽ Integrate stock validation & reduction with lock protection.         │
│ ◽ Add Review & Rating modules + Wishlist features.                    │
└──────────────────────────────────┬─────────────────────────────────────┘
                                   │
                                   ▼
┌────────────────────────────────────────────────────────────────────────┐
│ Phase 4: Integrations, Admin Board & Production Prep (Milestone 4)    │
├────────────────────────────────────────────────────────────────────────┤
│ ◽ Implement Simulated Payment Flow (COD & Razorpay mock endpoints).    │
│ ◽ Build Admin Dashboard stats (Revenue, Orders count, User registration)│
│ ◽ Generate Swagger UI API documentation.                              │
│ ◽ Configure Docker Compose (App + MySQL) for local environment.       │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 7. Resume-Ready Deliverables (Accenture, Capgemini, TCS Digital, Deloitte Ready)

When presenting this project on your resume, highlight these technical achievements:
- **Stateless Authentication with JWT & Refresh Tokens:** Secured REST APIs using Spring Security 6, implementing a secure JWT token flow with sliding session expiration using refresh tokens stored securely in MySQL (or optionally Redis).
- **Role-Based Access Control (RBAC):** Established fine-grained security policies using method-level security (`@PreAuthorize`), ensuring admin features (product creation, order management, dashboard) are strictly isolated from client-facing endpoints.
- **Transactional Consistency & Stock Lock Control:** Developed transactional order-processing services utilizing JPA `@Transactional` to guarantee consistent stock adjustments, preventing race conditions or inventory inaccuracies during simultaneous checkouts.
- **Robust Exception Handling & Input Validation:** Built a unified global exception handling layer using `@RestControllerAdvice`, resulting in a zero-stacktrace leakage security profile, paired with JSR-383 Validation to sanitize and validate request bodies.
- **Optimized Data Retrieval:** Designed optimized pagination, search, and classification filters using Spring Data JPA Specifications, preventing server memory overflows and ensuring query performance over large product inventories.
- **Infrastructure Containerization:** Created custom `Dockerfile` and `docker-compose.yml` setups, automating multi-container orchestrations of Spring Boot applications and MySQL databases for instant deployment.
