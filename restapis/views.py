from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

# from models import User
# from serializer import UserSerializer error;
from .serializer import UserSerializer
from .models import User


# Create your views here.
@api_view(["GET"])
def get_users(request):
    users = User.objects.all()
    # return Response(UserSerializer({"name": "harry", "age": 23}).data)
    users_serialized = UserSerializer(users, many=True)
    return Response(users_serialized.data)


@api_view(["POST"])
def create_user(request):
    # return Response(UserSerializer({"name": "harry", "age": 23}).data)
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "DELETE"])
def user_detail(request, pk):
    try:
        user = User.objects.get(pk=pk)
        # get:when u got exactlty 1 record, fiilter: got a list of related felds;
    except User.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = UserSerializer(user)
        return Response(serializer.data)

    elif request.method == "PUT":
        serializer = UserSerializer(user, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
    elif request.method == "DELETE":
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# 📌 Django filter()
# What it does: Searches the database for matching records.
# What it returns: Always returns a QuerySet (a list-like collection)
# .Missing/Multiple items: Returns an empty collection if nothing matches; returns all matches if multiple exist.
# When to use: Use when you expect multiple items, an empty list, or want to chain more filters.Safety: Safe to use;
# never throws a crash exception.


# 📌 Django get() What it does: Fetches one specific record from the database.
# What it returns: Returns a single, direct object instance.
# Missing/Multiple items: Crashes with DoesNotExist if 0 items match;
# crashes with MultipleObjectsReturned if 2+ items match.
# When to use: Use only for unique lookups (like ID or UUID) where exactly one item must exist.
# Safety: Strict to use; requires try-except blocks to handle crashes.
