﻿from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST


def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        messages.error(request, "Usuario o contraseÃ±a incorrectos.")

    return render(request, "catequesis/auth/login.html")


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, "Has cerrado sesiÃ³n correctamente.")
    return redirect("login")