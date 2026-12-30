# WEEK 2 – Public Website and Fashion Storefront

GitHub Repository: https://github.com/ShyamChavda005/MetroBoutiqConnect.git

Metro Boutique Connect is a responsive Django fashion storefront built with template inheritance, dedicated public views, category listings, product detail pages, search, and a validated contact form.

## Week 2 Features

- **Responsive Storefront Layout (`templates/base.html`)**
  - Header with brand mark, primary navigation, product search bar, account links (`Log in`, `Register`, `Log out`), and category navigation strip
  - Collapsible mobile menu drawer (`static/js/script.js`)
  - Multi-column footer with shop, store, account, and visit links
- **Public & Category Pages**
  - Home, About, Store Information, and Contact pages
  - Dedicated pages for Costumes, Wigs, Lingerie, Accessories, and Shoes
- **Product Catalogue & Search**
  - Categories overview (`/categories/`) and category listing pages (`/categories/<slug>/`)
  - Full product catalogue (`/products/`) with category filtering and search query support
  - Product detail pages (`/products/<slug>/`) showing images, pricing, sizes, colours, care notes, availability, and related items
  - Dedicated search page (`/search/?q=...`) with empty-query and no-results handling
- **Contact Form Validation**
  - Handled directly in `apps/core/views.py` with whitespace trimming, numeric name rejection, email validation, minimum message length, preserved inputs on error, and success confirmation message

## Week 2 Routes

| Route | Page |
| --- | --- |
| `/` | Home |
| `/about/` | About |
| `/store-info/` | Store Information |
| `/contact/` | Contact (with validation) |
| `/search/?q=...` | Product Search |
| `/costumes/` | Costumes |
| `/wigs/` | Wigs |
| `/lingerie/` | Lingerie |
| `/accessories/` | Accessories |
| `/shoes/` | Shoes |
| `/categories/` | All Categories |
| `/categories/<slug>/` | Category Listing |
| `/products/` | Product Catalogue |
| `/products/<slug>/` | Product Detail |

## Run Locally

```powershell
.\venv\Scripts\Activate.ps1
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Testing

```powershell
python manage.py check
python manage.py test -v 2
```

Tested for:
- All public pages returning `200` for anonymous and logged-in visitors
- Homepage links, header search, category navigation, mobile toggle, and static images
- Catalogue filtering, product detail pages, search results (hit, empty, no match), and `404` for unknown slugs
- Contact form valid submission and invalid/whitespace inputs preserving entered values
- POST-only logout behavior (`GET /accounts/logout/` returns `405`)
