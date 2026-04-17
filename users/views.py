from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .models import User

def register_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        role = request.POST["role"]
        user = User.objects.create_user(username=username, password=password, role=role)
        login(request, user)
        return redirect("dashboard")
    return render(request, "users/register.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
    return render(request, "users/login.html")

def dashboard_view(request):
    if request.user.role == "employer":
        return render(request, "users/employer_dashboard.html")
    elif request.user.role == "seeker":
        return render(request, "users/seeker_dashboard.html")
    else:
        return render(request, "users/admin_dashboard.html")
