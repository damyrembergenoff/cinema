import requests
from django.shortcuts import render, redirect
import jwt
from datetime import datetime, timezone

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        url = request.build_absolute_uri("/api/token")
        response = requests.post(url, data={
            "username": username,
            "password": password
        })

        if response.status_code == 200:
            tokens = response.json()
            request.session["access"] = tokens["access"]
            request.session["refresh"] = tokens["refresh"]
            return redirect("profile")
        else:
            return render(request, "users/login.html", {"error": "Login xato!"})
    
    return render(request, "users/login.html")

def logout_view(request):
    request.session.flush()
    return redirect("login")

def profile_view(request):
    access_token = request.session.get("access")
    if not access_token:
        return redirect("login")
    
    return render(request, "users/profile.html")

def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name").strip()
        last_name = request.POST.get("last_name").strip()
        username = request.POST.get("username").strip()
        password = request.POST.get("password").strip()
        phone = request.POST.get("phone").strip()
        
        url = request.build_absolute_uri("/api/users/register")

        response = requests.post(url, data={
            "first_name": first_name,
            "last_name": last_name,
            "username": username,
            "password": password,
            "phone": phone
        })

        if response.status_code in (200, 201):
            return redirect("login")
        
    return render(request, "users/register.html")

def get_valid_access_token(request):
    access = request.session.get("access")
    refresh = request.session.get("refresh")

    try:
        payload = jwt.decode(access, options={"verify_signature": False})
        exp = payload.get("exp")
        if exp and datetime.now(timezone.utc).timestamp < exp:
            return access
    except Exception:
        pass

    refresh_url = request.build_absolute_uri("/api/token/refresh/")
    refresh_response = requests.post(refresh_url, data={"refresh": refresh})

    if refresh_response.status_code == 200:
        new_access = refresh_response.json()["access"]
        request.session["access"] = new_access
        return new_access
    else:
        return None