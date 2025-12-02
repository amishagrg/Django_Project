from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

# Create your views here.


def register_user(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "User created successfully. You can now log in.")

            return render(request, "auth_service/register_success.html")
        else:
            return render(request, "auth_service/register.html", {"form": form})

    return render(request, "auth_service/register.html")


def login_user(request):
    next = request.GET.get("next") or request.POST.get("next")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            print("user is authenticated")
            return redirect(next)
        else:
            print("user is not authenticated")
    context = {}
    return render(request, "auth_service/login.html", context)


def logout_user(request):
    next = request.POST.get("next", "login_user")
    logout(request)
    return redirect(next)