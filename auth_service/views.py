from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .forms import RegisterForm, EmailLoginForm


def register_user(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully.")
            return redirect("login_user")
    else:
        form = RegisterForm()

    return render(request, "auth_service/register.html", {"form": form})


def login_user(request):
    next_url = request.GET.get("next") or request.POST.get("next")

    if request.method == "POST":
        form = EmailLoginForm(request, data=request.POST)
        if form.is_valid():
            email = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, email=email, password=password)
            if user:
                login(request, user)
                return redirect(next_url or "/")
            else:
                messages.error(request, "Invalid credentials")
    else:
        form = EmailLoginForm()

    return render(request, "auth_service/login.html", {"form": form})


def logout_user(request):
    logout(request)
    return redirect("login_user")