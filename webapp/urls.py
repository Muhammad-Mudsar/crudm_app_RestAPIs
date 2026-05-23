from django.urls import path, include
from . import views

urlpatterns = [
    path("home", views.home, name="webapp.home"),
    path("login/", views.login_view, name="webapp.login"),
    path("logout/", views.logout_view, name="webapp.logout"),
    path("signup/", views.signup_view, name="signup"),
]
