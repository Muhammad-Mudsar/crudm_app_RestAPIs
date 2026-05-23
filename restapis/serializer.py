# serilizer: help to transform our data from model to json
# from complex data to a easily formatable/transformable data.

from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = "__all__"
