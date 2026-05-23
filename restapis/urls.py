from django.urls import path
from restapis.views import get_users, create_user, user_detail

urlpatterns = [
    path("users/", get_users, name="get users"),
    path("user/create/", create_user, name="get user"),
    path("user/<int:pk>/", user_detail, name="get user"),
]
