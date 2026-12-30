from django.http import Http404
from django.shortcuts import render

from apps.catalog.data import *


def index(request):
    category_slug = request.GET.get('category', '').strip().lower()
    query = request.GET.get('q', '').strip()
    active_category = get_category(category_slug) if category_slug else None

    if query:
        products = search_products(query)
        if active_category:
            products = [item for item in products if item['category'] == category_slug]
    elif category_slug:
        products = get_products_by_category(category_slug) if active_category else []
    else:
        products = PRODUCTS

    return render(request, 'catalog/product_list.html', {
        'products': products,
        'categories': CATEGORIES,
        'active_category': active_category,
        'selected_category_slug': category_slug,
        'query': query,
    })


def product_detail(request, slug):
    product = get_product(slug)
    if not product:
        raise Http404('Product not found.')

    return render(request, 'catalog/product_detail.html', {
        'product': product,
        'related_products': get_related_products(product),
    })
