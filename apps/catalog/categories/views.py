from django.http import Http404
from django.shortcuts import render

from apps.catalog.data import CATEGORIES, get_category, get_products_by_category


def index(request):
    return render(request, 'catalog/categories_list.html', {
        'categories': CATEGORIES,
    })


def category_detail(request, slug):
    category = get_category(slug)
    if not category:
        raise Http404('Category not found.')

    return render(request, 'core/category_page.html', {
        'category': category,
        'products': get_products_by_category(slug),
        'other_categories': [item for item in CATEGORIES if item['slug'] != slug],
    })
