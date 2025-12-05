from rest_framework import serializers
from .models import Signup
from django.contrib.auth.hashers import make_password

class SignupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Signup
        fields = '__all__'
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def create(self, validated_data):
        # Hash password before save
        validated_data["password"] = make_password(validated_data["password"])
        return super().create(validated_data)
