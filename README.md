# Wholesale B2B Ordering Platform

A command-line B2B ordering platform built in Python, designed to manage products, categories, clients, and orders for wholesale businesses.

> Built as a portfolio project targeting backend/ERP developer roles. The architecture mirrors real-world ERP systems like Odoo — clean separation of concerns across models, database, services, and interface layers.

---

## Architecture

The project follows a strict 4-layer architecture:

```
cli/          → user interaction only (menus, prompts)
services/     → business logic, validation, permissions
database/     → SQL queries, data persistence (SQLite)
models/       → data shape and field-level validation (OOP)
```

Each layer only communicates with the layer directly below it. This means the CLI never touches the database, and the database never contains business logic.

---

## Features

### ✅ Implemented

- **Categories** — full CRUD with name uniqueness enforcement
- **Products** — full CRUD with SKU uniqueness, enum validation (kg/piece), JSON field serialization
- **Role-based permissions** — employees see and do more than clients based on a permission list
- **Layered validation** — model-level (field rules) + service-level (business rules like uniqueness)
- **Clean CLI** — context-aware menus that hide restricted options based on current user permissions

### 🔄 In Progress

- Clients & client roles
- Employees & employee roles
- Orders & order items
- Login / authentication
- Favorites

---

## Project Structure

```
wholesale_app/
│
├── app.py                        # entry point
│
├── lib/
│   ├── enums.py                  # SellingUnit, OrderStatus
│   └── helpers.py                # check_permission utility
│
├── models/
│   ├── category.py
│   ├── product.py
│   ├── user.py                   # User, Client, Employee
│   ├── address.py
│   ├── role.py                   # ClientRole, EmployeeRole
│   ├── order.py                  # Order, OrderItem
│   └── favorite.py
│
├── database/
│   ├── database.py               # connection, table creation, repo injection
│   ├── category_repo.py
│   └── product_repo.py
│
├── services/
│   ├── category_service.py
│   └── product_service.py
│
└── cli/
    ├── category_menu.py
    └── product_menu.py
```

---

## Key Technical Decisions

**Dependency injection**
All repositories share a single SQLite connection, injected from `Database.__init__`. No repo creates its own connection.

**Model as validation gate**
Every `add` and `update` operation instantiates the relevant model first. If the data is invalid, it never reaches the database.

**`sqlite3.Row` as row factory**
All DB queries return named rows (`row['name']` instead of `row[0]`), making the code readable and resilient to column order changes.

**`_deserialize()` in repositories**
JSON fields (`visible_to`, `permissions`, `delivery_days`) and SQLite booleans (`active`) are converted to native Python types at the repo level, keeping the service layer clean.

**Services call services**
`ProductService` depends on `CategoryService`, not `CategoryRepository` directly. Business rules are reused, not duplicated.

**Permission system**
A lightweight `check_permission(current_user, permission)` helper is called both in the CLI (UX — hide options) and in the service layer (security — enforce rules).

---

## Setup

```bash
# Clone the repo
git clone https://github.com/amniuelmohamed/wholesale-app.git
cd wholesale-app

# No dependencies required — uses Python standard library only
python app.py
```

---

## Requirements

- Python 3.10+
- No external libraries (uses `sqlite3`, `json`, `enum` from standard library)

---

## Roadmap

- [ ] Client & employee management
- [ ] Order placement and lifecycle (pending → confirmed → delivered)
- [ ] Login system with session management
- [ ] Role-based menu visibility after login
- [ ] Version 2: REST API using FastAPI + PostgreSQL

---

## Why This Project

This project was built to demonstrate:

- Clean OOP in Python (inheritance, properties, encapsulation)
- Relational database design (foreign keys, many-to-many, normalization)
- Layered backend architecture (the same pattern used in Odoo)
- Real business logic (B2B ordering, role permissions, product visibility)

---

## Author

Built by Momo — actively looking for Python/Odoo developer roles in Belgium.
