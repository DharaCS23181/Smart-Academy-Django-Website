from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import WebsiteUser
from django.contrib.auth.hashers import make_password, check_password

def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if WebsiteUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
        else:
            WebsiteUser.objects.create(
                username=username,
                email=email,
                password=make_password(password)  # store hashed password
            )
            messages.success(request, "Account created successfully!")
            return redirect('signin')

    return render(request, "signup.html")


def signin_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        try:
            user = WebsiteUser.objects.get(username=username)
            if check_password(password, user.password):  # verify hash
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('home')
            else:
                messages.error(request, "Invalid password")
        except WebsiteUser.DoesNotExist:
            messages.error(request, "User not found")

    return render(request, "signin.html")


def signout_view(request):
    request.session.flush()
    return redirect('signin')




def home(request):
    return render(request, "home.html")

def demo(request):
    return render(request, "demo.html")

def pricing(request):
    return render(request, "pricing.html")

# def signin(request):
#     return render(request, "signin.html")

# def signup(request):
#     return render(request, "signup.html")
