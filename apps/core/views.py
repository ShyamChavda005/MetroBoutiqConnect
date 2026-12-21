from django.shortcuts import render

# Create your views here.
def home(request) :
    return render(request, 'core/home.html')


def contact(request) :
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        
        if name == '' or name is None:
            return render(request, 'core/contact.html', {'error': 'Name is required.'})
        if name.isdigit():
            return render(request, 'core/contact.html', {'error': 'Name cannot be a number.'})
        if email == '' or email is None :
            return render(request, 'core/contact.html', {'error': 'Email is required.'})
        if '@' not in email or '.com' not in email :
            return render(request, 'core/contact.html', {'error': 'Invalid Email Format.'})
        if message == '' or message is None :
            return render(request, 'core/contact.html', {'error': 'Message is required.'})
    
    return render(request, 'core/contact.html')


def about(request) :
    return render(request, 'core/about.html')

