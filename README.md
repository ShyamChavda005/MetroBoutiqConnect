# Metro Boutique Connect

GitHub Repository: https://github.com/ShyamChavda005/MetroBoutiqConnect.git

Metro Boutique Connect is a Django-based fashion boutique web application for browsing fashion collections—costumes, wigs, lingerie, accessories, and shoes—with a responsive storefront layout and modular apps prepared for future e-commerce features.

## Features

- **Responsive Storefront:** Two-row desktop/laptop navigation bar, compact mobile search strip, accessible slide-down mobile menu, and multi-column footer.
- **Public & Category Pages:** Home, About, Store Information, Contact, and dedicated pages for Costumes, Wigs, Lingerie, Accessories, and Shoes.
- **Catalogue, Product Details & Search:** Categories overview, category listings, full product catalogue with filtering, product detail pages (pricing, sizes, colours, care notes, availability, related items), and product search with empty/no-results states.
- **Accounts:** Login, registration, and POST-only logout routes.
- **Contact Form Validation:** Server-side validation with whitespace trimming, email validation, numeric-name check, preserved inputs on error, and success confirmation message.
- **Modular App Structure:** Organized under `apps/` with catalog modules grouped under `apps/catalog/` and a dedicated `administration` app separate from Django's built-in `/admin/`.
- **Environment & Media Setup:** Uses `.env` (`SECRET_KEY`, `DEBUG`), SQLite, static studio photography in `static/images/`, and media serving when `DEBUG=True`.

## Project Structure

```text
MetroBoutique/
|-- apps/
|   |-- accounts/
|   |-- administration/
|   |-- cart/
|   |-- catalog/
|   |   |-- data.py
|   |   |-- categories/
|   |   |-- inventory/
|   |   |-- products/
|   |   `-- variants/
|   |-- core/
|   |-- orders/
|   |-- promotions/
|   `-- wishlist/
|-- media/
|-- static/
|   |-- css/
|   |-- images/
|   `-- js/
|-- templates/
|   |-- accounts/
|   |-- catalog/
|   |-- core/
|   |-- includes/
|   `-- base.html
|-- theme/
|-- MetroBoutiqueConnect/
|-- .gitignore
|-- manage.py
|-- README.md
`-- requirements.txt
```

## Key Routes

| Route | Description |
| --- | --- |
| `/` | Home page |
| `/about/` | About page |
| `/store-info/` | Store hours, shipping, returns, and sizing info |
| `/contact/` | Contact details and enquiry form |
| `/search/?q=...` | Product search |
| `/costumes/`, `/wigs/`, `/lingerie/`, `/accessories/`, `/shoes/` | Category landing pages |
| `/categories/` | All categories overview |
| `/categories/<slug>/` | Category listing page |
| `/products/` | Full product catalogue (supports `?category=` and `?q=`) |
| `/products/<slug>/` | Product detail page |
| `/accounts/login/` | Customer login |
| `/accounts/register/` | Customer registration |
| `/accounts/logout/` | Logout (POST-only) |
| `/admin/` | Django Admin |

## Tech Stack

- Python 3.13
- Django 6.1
- SQLite
- Tailwind CSS (storefront styling) + Django Tailwind theme setup
- HTML, CSS, JavaScript
- `python-dotenv`

## Local Setup

1. Create and activate a virtual environment:

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
SECRET_KEY=your-local-secret-key
DEBUG=True
```

4. Apply migrations and start the server:

```powershell
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Useful Commands

```powershell
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py test
```

## Notes

- Do not commit `.env`, `db.sqlite3`, `venv/`, or private uploads in `media/`. They are excluded via `.gitignore`.
- Storefront product/category listings currently use `apps/catalog/data.py`. Database models and interactive workflows for cart, wishlist, orders, inventory, promotions, and administration can be layered in cleanly.
