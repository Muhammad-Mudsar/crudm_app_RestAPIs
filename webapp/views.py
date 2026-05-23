from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserSignUpForm


# Create your views here.
def home(request):
    template_data = {}
    template_data["title"] = "CRUDM Home"
    # chk the logged in user
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        # authenticate the user
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "You are now logged in")
            # then we have to redirect to a page
            return redirect("webapp.home")
        else:
            messages.error(request, "Invalid Username or Password")

    else:
        return render(
            request,
            "home.html",
            {
                "template_data": template_data,
            },
        )


def login_view(request):
    pass


def logout_view(request):
    logout(request)
    messages.success(request, "You Are Now Logged Out!")
    return redirect("webapp.home")


def signup_view(request):
    template_data = {}
    template_data["title"] = "Account SignUp"
    if request.method == "POST":
        form = UserSignUpForm(request.POST)
        # declared object of UserSignUpForm class named form #it will acquire properts of that class.
        if form.is_valid():
            form.save()
        # here we can add logic 2FA process OTP to user.
        # Authenticate and login user
        username = form.cleaned_data.get("username")
        password = form.cleaned_data.get("password1")
        user = authenticate(username=username, password=password)

        login(
            request, user
        )  # we imported login from dj, redirect registered  user to login
        messages.success(request, "Your Are Successfully Registered")
        return redirect("home")
    else:
        form = UserSignUpForm()
        template_data["form"] = form

    return render(request, "signup.html", {"template_data": template_data})
