from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import auth, messages


# Create your views here.
def home(request):
    return render(request, "home.html")


def register(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')
        email = request.POST.get('email', '').strip()

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect("register")

        if User.objects.filter(username=username).exists():
            messages.info(request, "Username already exists")
            return redirect("register")

        if email and User.objects.filter(email=email).exists():
            messages.info(request, "Email already registered")
            return redirect("register")

        user = User.objects.create_user(username=username, password=password, email=email, first_name=first_name, last_name=last_name)
        user.save()
        messages.success(request, "Account created successfully. Please log in.")
        return redirect("login_user")

    return render(request, "register.html")


def login_user(request):
    if request.method == "POST":
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        user = auth.authenticate(username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect("home")

        else:
            messages.error(request, "Invalid username or password")
            return redirect("login_user")

    else:
        return render(request, "login.html")


def logout_user(request):
    auth.logout(request)
    return redirect("home")
