from django.shortcuts import render, redirect

# Create your views here.

def register(request): 
    if request.method == 'POST' :
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        if username is None or username == '' :
            return render(request, 'accounts/register.html', {'error': 'Username is required', 'username': username, 'email': email})
        
        elif email is None or email == '' :
            return render(request, 'accounts/register.html', {'error': 'Email is required', 'username': username, 'email': email})
        
        elif '@' not in email or '.com' not in email:
            return render(request, 'accounts/register.html', {'error': 'Invalid Email Format', 'username': username, 'email': email})
        
        elif len(password1) < 8 :
            return render(request, 'accounts/register.html', {'error': 'Password must containts 8 characters.', 'username': username, 'email': email})
        
        elif password1 is None or password1 == '' :
            return render(request, 'accounts/register.html', {'error': 'Password is required', 'username': username, 'email': email})

        elif password2 is None or password2 == '' :
            return render(request, 'accounts/register.html', {'error': 'Confirm password is required', 'username': username, 'email': email})

        elif password1 != password2 :
            return render(request, 'accounts/register.html', {'error': 'Passwords do not match', 'username': username, 'email': email})
    
        else :
            return redirect('login')
        
    return render(request, 'accounts/register.html')


def login(request): 
    
    if request.method == 'POST': 
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        if username is None or username == '' :
            return render(request, 'accounts/login.html', {'error': 'Username is required'})
        
        if len(password) < 8 :
            return render(request, 'accounts/login.html', {'error': 'Password must containts 8 characters.'})
        
        if password is None or password == '' :
            return render(request, 'accounts/login.html', {'error': 'Password is required'})
    
    return render(request, 'accounts/login.html')