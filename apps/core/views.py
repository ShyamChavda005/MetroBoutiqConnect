from django.contrib import messages
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import Http404
from django.shortcuts import redirect, render

from apps.catalog.data import CATEGORIES, PRODUCTS, get_category, get_products_by_category, search_products


def home(request):
    featured_products = [item for item in PRODUCTS if item.get('featured')][:4]
    return render(request, 'core/home.html', {
        'categories': CATEGORIES,
        'featured_products': featured_products,
    })


def about(request):
    return render(request, 'core/about.html')


def store_info(request):
    return render(request, 'core/store_info.html')


def contact(request):
    errors = {}
    name = ''
    email = ''
    message = ''

    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        if not name:
            errors['name'] = 'Name is required.'
        elif name.isdigit():
            errors['name'] = 'Name cannot be a number.'

        if not email:
            errors['email'] = 'Email is required.'
        else:
            try:
                validate_email(email)
            except ValidationError:
                errors['email'] = 'Please enter a valid email address.'

        if not message:
            errors['message'] = 'Message is required.'
        elif len(message) < 5:
            errors['message'] = 'Please enter a short message (at least 5 characters).'

        if not errors:
            messages.success(
                request,
                f'Thank you, {name}. Your message has been received and our team will reply soon.',
            )
            return redirect('contact')

    return render(request, 'core/contact.html', {
        'errors': errors,
        'name': name,
        'email': email,
        'message': message,
    })


def _category_view(request, slug):
    category = get_category(slug)
    if not category:
        raise Http404('Category not found.')

    return render(request, 'core/category_page.html', {
        'category': category,
        'products': get_products_by_category(slug),
        'other_categories': [item for item in CATEGORIES if item['slug'] != slug],
    })


def costumes(request):
    return _category_view(request, 'costumes')


def wigs(request):
    return _category_view(request, 'wigs')


def lingerie(request):
    return _category_view(request, 'lingerie')


def accessories(request):
    return _category_view(request, 'accessories')


def shoes(request):
    return _category_view(request, 'shoes')


def search(request):
    query = request.GET.get('q', '').strip()
    return render(request, 'catalog/search.html', {
        'query': query,
        'results': search_products(query),
        'categories': CATEGORIES,
    })
