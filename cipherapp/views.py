from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RegistrationForm, LoginForm
from django.contrib.auth.models import User


@login_required
def cipher_view(request):
    from .utils import atbash_cipher, caesar_cipher, vigenere_cipher
    
    result = None
    if request.method == "POST":
        text = request.POST.get("text", "")
        cipher_type = request.POST.get("cipher")
        operation = request.POST.get("operation", "encrypt")
        
        if cipher_type == "atbash":
            # Atbash is symmetric - encrypt and decrypt are the same
            result = atbash_cipher(text)
        elif cipher_type == "caesar":
            shift = int(request.POST.get("shift", 3))
            decrypt = operation == "decrypt"
            result = caesar_cipher(text, shift, decrypt)
        elif cipher_type == "vigenere":
            key = request.POST.get("key", "")
            if key:
                decrypt = operation == "decrypt"
                result = vigenere_cipher(text, key, decrypt)
            else:
                messages.error(request, "Vigenere cipher requires a key!")
    
    return render(request, "cipherapp/cipher.html", {"result": result})


# Track login attempts in memory (simplest way)
login_attempts = {}

def register_view(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect("login")
    else:
        form = RegistrationForm()
    return render(request, "cipherapp/register.html", {"form": form})


def login_view(request):
    global login_attempts
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        username = request.POST.get("username")

        # Check if user is blocked
        if login_attempts.get(username, 0) >= 3:
            messages.error(request, "Your account is blocked due to too many failed attempts.")
            return redirect("login")

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            login_attempts[username] = 0  # reset attempts on success
            return redirect("cipher")
        else:
            login_attempts[username] = login_attempts.get(username, 0) + 1
            messages.error(request, f"Invalid credentials. Attempts left: {3 - login_attempts[username]}")

    else:
        form = LoginForm()
    return render(request, "cipherapp/login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")
