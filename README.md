# Metro Boutique Connect

Metro Boutique Connect is a Django-based fashion boutique project for browsing fashion collections and managing future store operations. The project currently includes a responsive store website, account registration and login forms, contact-page validation, Django Admin, and application modules for the main boutique domains.

## Current Features

### Implemented

- Home, About, and Contact pages
- Boutique collections preview for costumes, wigs, lingerie, accessories, and shoes
- Registration and login pages with server-side form validation
- Contact form validation
- Django Admin interface
- Modular Django apps for accounts, administration, cart, categories, inventory, orders, products, promotions, variants, and wishlist
- SQLite database
- Tailwind CSS/DaisyUI-ready theme structure
- Static and media file configuration

### Project Modules

The commerce modules are currently under development. Their index routes return placeholder JSON responses:

| Route | Module | Current response |
| --- | --- | --- |
| `/` | Core | Home page |
| `/accounts/login/` | Accounts | Login form |
| `/accounts/register/` | Accounts | Registration form |
| `/administration/` | Administration | Dashboard placeholder |
| `/cart/` | Cart | Cart placeholder |
| `/categories/` | Categories | Category placeholder |
| `/inventory/` | Inventory | Inventory placeholder |
| `/orders/` | Orders | Orders placeholder |
| `/products/` | Products | Products placeholder |
| `/promotions/` | Promotions | Promotions placeholder |
| `/variants/` | Variants | Variants placeholder |
| `/wishlist/` | Wishlist | Wishlist placeholder |
| `/admin/` | Django Admin | Built-in administration interface |

## Technology Stack

- Python 3.13
- Django 6.1
- PostgreSQL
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
|   |-- categories/
|   |-- core/
|   |-- inventory/
|   |-- orders/
|   |-- products/
|   |-- promotions/
|   |-- variants/
|   `-- wishlist/
|-- media/
|-- static/
|   |-- css/
|   `-- js/
|-- templates/
|   |-- accounts/
|   `-- core/
|-- theme/
|   |-- static/
|   |-- static_src/
|   `-- templates/
|-- MetroBoutiqueConnect/
|-- db.sqlite3
`-- manage.py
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

3. Install the required packages.

```powershell
python -m pip install --upgrade pip
python -m pip install Django django-tailwind django-browser-reload python-dotenv
```

4. Apply database migrations.

```powershell
python manage.py migrate
```

5. Create an administrator account for Django Admin.

```powershell
python manage.py createsuperuser
```

6. Start the development server.

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Environment Configuration

The project reads `django_secret_key` from the environment through `python-dotenv`. Create a `.env` file in the project root for local development:

```env
django_secret_key=your-local-secret-key
```

Do not commit a real secret key or `.env` file. The repository currently ignores `.env` and `.env.*`.

For production, set `DEBUG=False`, configure `ALLOWED_HOSTS`, use a strong secret key, and replace SQLite with the database required by the deployment environment.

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

## Routes

- Home: `http://127.0.0.1:8000/`
- About: `http://127.0.0.1:8000/about/`
- Contact: `http://127.0.0.1:8000/contact/`
- Login: `http://127.0.0.1:8000/accounts/login/`
- Registration: `http://127.0.0.1:8000/accounts/register/`
- Django Admin: `http://127.0.0.1:8000/admin/`

## Development Status

This repository is an initial Django application setup. It provides the layout, navigation, validation, route structure, app modules, and theme foundation. Product, category, variant, inventory, cart, wishlist, order, promotion, and administration database models and workflows still need to be implemented.
# Metro Boutique Connect

Metro Boutique Connect is a Django-based fashion boutique project for browsing fashion collections and managing future store operations. The project currently includes a responsive store website, account registration and login forms, contact-page validation, Django Admin, and application modules for the main boutique domains.

## Current Features

### Implemented

- Home, About, and Contact pages
- Boutique collections preview for costumes, wigs, lingerie, accessories, and shoes
- Registration and login pages with server-side form validation
- Contact form validation
- Django Admin interface
- Modular Django apps for accounts, administration, cart, categories, inventory, orders, products, promotions, variants, and wishlist
- SQLite database
- Tailwind CSS/DaisyUI-ready theme structure
- Static and media file configuration

### Project Modules

The commerce modules are currently under development. Their index routes return placeholder JSON responses:

| Route | Module | Current response |
| --- | --- | --- |
| `/` | Core | Home page |
| `/accounts/login/` | Accounts | Login form |
| `/accounts/register/` | Accounts | Registration form |
| `/administration/` | Administration | Dashboard placeholder |
| `/cart/` | Cart | Cart placeholder |
| `/categories/` | Categories | Category placeholder |
| `/inventory/` | Inventory | Inventory placeholder |
| `/orders/` | Orders | Orders placeholder |
| `/products/` | Products | Products placeholder |
| `/promotions/` | Promotions | Promotions placeholder |
| `/variants/` | Variants | Variants placeholder |
| `/wishlist/` | Wishlist | Wishlist placeholder |
| `/admin/` | Django Admin | Built-in administration interface |

## Technology Stack

- Python 3.13
- Django 6.1
- PostgreSQL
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
|   |-- categories/
|   |-- core/
|   |-- inventory/
|   |-- orders/
|   |-- products/
|   |-- promotions/
|   |-- variants/
|   `-- wishlist/
|-- media/
|-- static/
|   |-- css/
|   `-- js/
|-- templates/
|   |-- accounts/
|   `-- core/
|-- theme/
|   |-- static/
|   |-- static_src/
|   `-- templates/
|-- MetroBoutiqueConnect/
|-- db.sqlite3
`-- manage.py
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

3. Install the required packages.

```powershell
python -m pip install --upgrade pip
python -m pip install Django django-tailwind django-browser-reload python-dotenv
```

4. Apply database migrations.

```powershell
python manage.py migrate
```

5. Create an administrator account for Django Admin.

```powershell
python manage.py createsuperuser
```

6. Start the development server.

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Environment Configuration

The project reads `django_secret_key` from the environment through `python-dotenv`. Create a `.env` file in the project root for local development:

```env
django_secret_key=your-local-secret-key
```

Do not commit a real secret key or `.env` file. The repository currently ignores `.env` and `.env.*`.

For production, set `DEBUG=False`, configure `ALLOWED_HOSTS`, use a strong secret key, and replace SQLite with the database required by the deployment environment.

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

## Routes

- Home: `http://127.0.0.1:8000/`
- About: `http://127.0.0.1:8000/about/`
- Contact: `http://127.0.0.1:8000/contact/`
- Login: `http://127.0.0.1:8000/accounts/login/`
- Registration: `http://127.0.0.1:8000/accounts/register/`
- Django Admin: `http://127.0.0.1:8000/admin/`

## Development Status

This repository is an initial Django application setup. It provides the layout, navigation, validation, route structure, app modules, and theme foundation. Product, category, variant, inventory, cart, wishlist, order, promotion, and administration database models and workflows still need to be implemented.
