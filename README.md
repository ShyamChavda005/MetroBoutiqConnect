# WEEK 1 – Project Initialization and Django Setup

GitHub Repository: https://github.com/ShyamChavda005/MetroBoutiqConnect.git

# Metro Boutique Connect

Metro Boutique Connect is a Django-based fashion boutique project for browsing fashion collections and managing future store operations. The project includes a responsive store website, account registration and login pages, contact-page validation, Django Admin, and modular apps grouped cleanly for the main boutique domains.

## Current Features

### Implemented

- Home, About, and Contact pages
- Boutique collections preview for costumes, wigs, lingerie, accessories, and shoes
- Reusable responsive base template (`templates/base.html`) with static CSS/JS loading
- Registration, login, and logout URL routing
- Django Admin interface
- Modular Django apps under `apps/`, with catalog modules grouped in `apps/catalog/` (`categories`, `inventory`, `products`, `variants`)
- Custom `administration` app (separate from Django's built-in `/admin/`)
- SQLite database setup
- Tailwind CSS/DaisyUI-ready theme structure
- Static (`static/`) and media (`media/`) file configuration, including dev media serving when `DEBUG=True`
- Environment variable configuration via `.env` (`SECRET_KEY` and `DEBUG`) with `.env.example` template
- `requirements.txt` and `.gitignore` configured to exclude secrets, local environment files, database, virtual environment, and uploaded media

### Project Modules

The commerce modules are currently placeholders returning JSON responses for Week 1 setup:

| Route | Module | Current response |
| --- | --- | --- |
| `/` | Core | Home page |
| `/about/` | Core | About page |
| `/contact/` | Core | Contact page |
| `/accounts/login/` | Accounts | Login page |
| `/accounts/register/` | Accounts | Registration page |
| `/accounts/logout/` | Accounts | Logout endpoint (POST) |
| `/administration/` | Administration | Dashboard placeholder |
| `/cart/` | Cart | Cart placeholder |
| `/categories/` | Catalog / Categories | Category placeholder |
| `/inventory/` | Catalog / Inventory | Inventory placeholder |
| `/orders/` | Orders | Orders placeholder |
| `/products/` | Catalog / Products | Products placeholder |
| `/promotions/` | Promotions | Promotions placeholder |
| `/variants/` | Catalog / Variants | Variants placeholder |
| `/wishlist/` | Wishlist | Wishlist placeholder |
| `/admin/` | Django Admin | Built-in administration interface |

## Technology Stack

- Python 3.13
- Django 6.1
- SQLite
- Django Tailwind
- Tailwind CSS
- DaisyUI theme sources
- HTML/CSS/JavaScript
- python-dotenv

## Project Structure

```text
MetroBoutique/
|-- apps/
|   |-- accounts/
|   |-- administration/
|   |-- cart/
|   |-- catalog/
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
|   `-- core/
|-- theme/
|   |-- static/
|   |-- static_src/
|   `-- templates/
|-- MetroBoutiqueConnect/
|-- .env.example
|-- .gitignore
|-- manage.py
|-- README.md
`-- requirements.txt
```

## Prerequisites

- Python 3.13 or a compatible Python 3 version
- `pip`
- A virtual environment tool

## Installation and Setup

1. Open a terminal in the project directory.

```powershell
cd D:\BrainyBeam\Tasks\Task2\MetroBoutique
```

2. Create and activate a virtual environment.

```powershell
py -3.13 -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell prevents virtual environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

3. Install the required packages from `requirements.txt`.

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

4. Create a `.env` file from `.env.example` and set a local `SECRET_KEY`.

```powershell
Copy-Item .env.example .env
```

5. Apply database migrations.

```powershell
python manage.py migrate
```

6. Create an administrator account for Django Admin.

```powershell
python manage.py createsuperuser
```

7. Start the development server.

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Environment Configuration

The project reads `SECRET_KEY` and `DEBUG` from `.env` through `python-dotenv`. See `.env.example`:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
```

Do not commit a real secret key or `.env` file. `.gitignore` ignores `.env` and `.env.*` (while keeping `.env.example`).

For production, set `DEBUG=False`, configure `ALLOWED_HOSTS`, use a strong secret key, and use a production database.

## Development Commands

```powershell
# Check project configuration
python manage.py check

# Apply migrations
python manage.py migrate

# Run development server
python manage.py runserver

# Run tests
python manage.py test

# Create migration files
python manage.py makemigrations

# Open Django shell
python manage.py shell
```

## Development Status

This repository completes the Week 1 Django project initialization, configuration, routing, static/media setup, base layout, and smoke tests. Product, category, variant, inventory, cart, wishlist, order, promotion, and administration database models and workflows will be implemented in upcoming weeks.
