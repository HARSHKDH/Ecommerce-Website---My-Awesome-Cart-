# My Awesome Cart — Django E-Commerce Website

**My Awesome Cart** is a server-rendered e-commerce storefront built with Django. Visitors can browse a product catalogue, open product detail pages, search for products, add items to a cart, place an order through a checkout page, and track that order. A separate marketing landing page introduces the store.

This is a learning / portfolio project. It runs on Django's defaults: a SQLite database, Django's template engine, and Bootstrap 5, Font Awesome, and Google Fonts loaded from public CDNs. There is no JavaScript build step and no payment-gateway integration — checkout records order details in the database.

## Features

### Storefront (`shop` app)

- **Product listing** — the shop home page renders products as responsive cards showing an image, a category label, the product name, a short description, and the price.
- **Product detail pages** — a dedicated page per product (`prodview`).
- **Search** — a search page for finding products in the catalogue.
- **Cart** — add products from the listing, then review the cart in a popover that lists each item, its quantity (adjustable with on-screen +/- controls), and a running total. Cart actions are confirmed with toast notifications.
- **Checkout** — a checkout page for placing an order.
- **Order tracking** — a tracker page for checking order status; the data model stores order updates with timestamps (see `shop/migrations/`).
- **About and Contact** — informational pages for the store.

### Landing page (`Ecommerce` project)

- A standalone marketing page (`Ecommerce/templates/index.html`) with a hero section, call-to-action buttons, feature cards, and a footer with social links.

### Under the hood

- **Django admin** — the project includes Django's admin configuration (`shop/admin.py`); create a superuser to manage the store's data through the admin site.
- **Migrations** — schema changes live in `shop/migrations/`, including an `OrderUpdate` model with a `timestamp` field.
- **SQLite database** — `db.sqlite3` is committed to the repository, so the project runs out of the box.

## Tech stack

| Layer | Technology |
| --- | --- |
| Backend | Python + Django (ORM, views, templates) |
| Database | SQLite (Django default; `db.sqlite3` in the repo root) |
| Frontend | Django templates, HTML, CSS, and JavaScript |
| Styling | Bootstrap 5, Font Awesome 6, Google Fonts — loaded via CDN |

## Getting started

### Prerequisites

- Python 3.8 or newer
- git and pip

### Install and run

```bash
# 1. Clone the repository
git clone https://github.com/HARSHKDH/Ecommerce-Website---My-Awesome-Cart-.git
cd Ecommerce-Website---My-Awesome-Cart-

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install Django
#    (the repo does not include a requirements.txt, so install Django directly)
pip install django

# 4. Apply database migrations
python manage.py migrate

# 5. Start the development server
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

### Optional: Django admin

```bash
python manage.py createsuperuser
```

Then sign in at http://127.0.0.1:8000/admin/ to manage the store's data.

### Starting from a clean database

The repository ships with a `db.sqlite3` file. To start with an empty database, delete `db.sqlite3` and run `python manage.py migrate` again.

## Usage example — a typical shopping flow

1. **Browse** — open the shop home page; products render as cards in a responsive grid.
2. **Add to cart** — use the add-to-cart button on a product card. A toast notification confirms the action and the cart popover updates.
3. **Adjust quantities** — use the +/- controls in the cart popover; the total recalculates.
4. **Checkout** — go to the checkout page and submit the order form to place an order.
5. **Track** — open the tracker page to check the order's status.
6. **Explore** — use search to find products, and the About / Contact pages for store information.

## Project structure

```text
.
├── manage.py                  # Django management entry point
├── db.sqlite3                 # SQLite database (committed to the repo)
├── Ecommerce/                 # Django project configuration
│   ├── settings.py            # Project settings
│   ├── urls.py                # Root URL configuration
│   ├── views.py               # Project-level views (landing page)
│   ├── asgi.py / wsgi.py      # ASGI / WSGI entry points
│   └── templates/
│       └── index.html         # Marketing landing page
└── shop/                      # Storefront application
    ├── models.py              # Data models (includes OrderUpdate with a timestamp)
    ├── views.py               # Storefront views
    ├── urls.py                # App routes
    ├── admin.py               # Django admin configuration
    ├── tests.py               # Test module
    ├── migrations/            # Database migrations
    └── templates/shop/
        ├── basic.html         # Base template the other pages extend
        ├── index.html         # Product listing + cart popover
        ├── prodview.html      # Product detail page
        ├── search.html        # Search page
        ├── checkout.html      # Checkout page
        ├── tracker.html       # Order tracking page
        ├── about.html         # About page
        └── contact.html       # Contact page
```

## Testing

```bash
python manage.py test
```

Tests live in `shop/tests.py`.

## Notes and limitations

- **No pinned dependencies** — there is no `requirements.txt`; install Django with `pip install django`.
- **CDN assets** — Bootstrap, Font Awesome, and Google Fonts load from public CDNs, so pages need internet access to render fully styled.
- **No payment processing** — checkout records order details; there is no payment-gateway integration.
- **Development-oriented** — the project is set up to run with Django's development server (`runserver`) and ships with no production deployment configuration (no Dockerfile or Procfile).

## License

Released under the MIT License — see [LICENSE](LICENSE).
