from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages

def home(request):
    books = [
        {'id': 1, 'title': 'The Midnight Library', 'price': 499, 'image': 'https://m.media-amazon.com/images/I/81eA+LfVz5L._SL1500_.jpg'},
        {'id': 2, 'title': 'Ikigai', 'price': 299, 'image': 'https://m.media-amazon.com/images/I/91bYsX41DVL._SL1500_.jpg'},
        {'id': 3, 'title': 'Rich Dad Poor Dad', 'price': 399, 'image': 'https://m.media-amazon.com/images/I/81bsw6fnUiL._SL1500_.jpg'},
        {'id': 4, 'title': 'Deep Work', 'price': 429, 'image': 'https://m.media-amazon.com/images/I/61H0K8C4vZL._SL1500_.jpg'},
        {'id': 5, 'title': 'The Psychology of Money', 'price': 349, 'image': 'https://m.media-amazon.com/images/I/71g2ednj0JL._SL1500_.jpg'},
        {'id': 6, 'title': 'Atomic Habits', 'price': 450, 'image': 'https://m.media-amazon.com/images/I/91bYsX41DVL._SL1500_.jpg'},
    ]
    return render(request, 'store/home.html', {'books': books})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('payment')  # 🔁 Redirect to payment after successful login
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'store/login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, 'Username already taken')
            elif User.objects.filter(email=email).exists():
                messages.error(request, 'Email already in use')
            else:
                User.objects.create_user(username=username, email=email, password=password)
                messages.success(request, 'Registration successful! You can now log in.')
                return redirect('login')
        else:
            messages.error(request, 'Passwords do not match')
    return render(request, 'store/register.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def buy_view(request):
    book = request.GET.get('book')
    price = request.GET.get('price')
    return render(request, 'store/buy.html', {'book': book, 'price': price})

def payment_view(request):
    return render(request, 'store/confirmation.html')  # ✅ Renders payment confirmation page