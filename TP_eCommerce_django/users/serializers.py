from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [
            "id",
            "last_name",
            "first_name",
            "email",
            "phone",
            "address",
            "zip_code",
            "city",
            "department",
            "job_title",
        ]
