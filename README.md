# My Awesome Cart – Django E‑Commerce Demo

## Quick review

[![CI](https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-/actions/workflows/ci.yml/badge.svg)](https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-/actions/workflows/ci.yml) · [Workflow results and preview artifacts](https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-/actions/workflows/ci.yml) · [Author portfolio](https://harshkdh.github.io/)

**Verification:** Django system checks and checkout, order and pricing tests.

**Demo scope:** Seeded product catalog; no live payment gateway. When a preview job succeeds, its screenshot is available under the workflow run’s Artifacts section.

### Application screenshot

![My Awesome Cart seeded storefront](docs/screenshots/my-awesome-cart.jpg)

Actual browser capture from [this CI run](https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-/actions/runs/52137283394). Catalog uses sample data; no payment gateway is involved.

### Reproduce locally

Requirements: Python 3.12. Run from the repository root; see the detailed setup below for environment variables and backend configuration.

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_catalog
python manage.py test
python manage.py runserver
```


**My Awesome Cart** is a small, server‑rendered e‑commerce website built with Django. It showcases a typical online‑store workflow – product browsing, detail pages, search, a client‑side cart, checkout, and order tracking – together with a separate marketing landing page.

The project is intended as a learning / portfolio piece, demonstrating how to wire up Django models, views, templates, and the admin interface without any external JavaScript build steps or payment gateway integration.

---

## Table of Contents
- [Why this project exists](#why-this-project-exists)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Database setup](#database-setup)
  - [Running the development server](#running-the-development-server)
- [Usage](#usage)
- [Admin interface](#admin-interface)
- [License](#license)

---

## Why this project exists
It serves as a **portfolio showcase** for a junior‑level developer. The code demonstrates:
- Basic Django project structure (project + app).
- Use of Django’s ORM for products, orders, and order updates.
- Server‑side rendering with Django templates and Bootstrap styling.
- Simple cart handling using Django sessions.
- A clean, responsive UI without a separate front‑end build pipeline.

---

## Features

```mermaid
flowchart LR
    A[Catalog and Bootstrap templates] --> B[Django views]
    B --> C[Cart and checkout]
    C --> D[(Orders and product database)]
    D --> E[Order tracking and admin]
```


| Category | Description |
|----------|-------------|
| **Landing page** | A marketing‑style home page (`Ecommerce/templates/index.html`) with hero section, feature cards, and footer. |
| **Product catalogue** | Grid view of products with image, category, name, short description, and price. |
| **Product detail** | Individual product page (`prodview`) showing full information and an "Add to cart" button. |
| **Search** | Search page that filters products by name or description. |
| **Cart** | Session‑based cart displayed in a pop‑over; users can adjust quantities with +/- controls and see a running total. |
| **Checkout** | Simple checkout form that records an order in the database (no payment processing). |
| **Order tracking** | Tracker page that shows status updates for a given order (model `OrderUpdate`). |
| **Static pages** | About and Contact pages with placeholder content. |
| **Admin** | Django admin configured for managing products, orders, and updates. |

---

## Tech Stack
| Layer | Technology |
|-------|------------|
| **Backend** | Python 3.12 recommended, Django 5.2 (ORM, views, templates) |
| **Database** | SQLite (default Django DB, file `db.sqlite3` included) |
| **Frontend** | Django templates, HTML, CSS, minimal JavaScript |
| **Styling** | Bootstrap 5, Font Awesome 6, Google Fonts (loaded via CDN) |

---

## Getting Started
### Prerequisites
- Python 3.12 recommended
- `git` and `pip`

### Installation
```bash
# 1. Clone the repository
git clone https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-.git
cd Ecommerce-Website---My-Awesome-Cart-

# 2. Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # On Windows use `venv\Scripts\activate`

# 3. Install the pinned project dependencies
pip install -r requirements.txt
```
> Local development requires `DJANGO_DEBUG=true`. On PowerShell, use `$env:DJANGO_DEBUG='true'`; on macOS/Linux use `export DJANGO_DEBUG=true`.

### Database setup
```bash
# Apply migrations and load demo catalog
python manage.py migrate
python manage.py seed_catalog

# (Optional) Create a superuser to access the admin site
python manage.py createsuperuser
```

### Running the development server
```bash
python manage.py runserver
```
The site will be available at `http://127.0.0.1:8000/`.

---

## Usage
- **Landing page** – Open `http://127.0.0.1:8000/` to see the marketing homepage.
- **Shop** – Visit `http://127.0.0.1:8000/shop/` to browse products.
- **Product detail** – Click a product card or go to `http://127.0.0.1:8000/shop/prodview/<id>/` (replace `<id>` with the product’s primary key).
- **Search** – Use the search form at `http://127.0.0.1:8000/shop/search/`.
- **Cart** – Add items from the catalogue; the cart appears as a pop‑over where you can adjust quantities.
- **Checkout** – Proceed to `http://127.0.0.1:8000/shop/checkout/` to place an order.
- **Order tracking** – After checkout, note the order ID and visit `http://127.0.0.1:8000/shop/tracker/` to view status updates.
- **Static pages** – About (`/shop/about/`) and Contact (`/shop/contact/`).

---

## Admin Interface
If you created a superuser, you can manage products, orders, and order updates via the Django admin at `http://127.0.0.1:8000/admin/`.

---

## License
This project is released under the MIT License (see `LICENSE`).


## Production configuration
Install from requirements.txt, then run `sh start.sh` on Python 3.12. Configure DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS and DATABASE_URL in the host environment. Development commands require DJANGO_DEBUG=true. The startup command imports the original 21-product demo catalog only into an empty database; it never imports customer, order, contact or account data from the old SQLite file. Bundled catalog images are collected into static files. New administrator-uploaded images require durable media storage configured separately before production use. Checkout records orders locally; this project does not include a payment gateway.


## Local verification

With development mode enabled, run `python manage.py check` and `python manage.py test`. Use fictional customer details and the demo catalog to test browsing, cart, checkout records and order tracking. No real payment is processed.
