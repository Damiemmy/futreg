from rest_framework import serializers
from core.models import User,HostRequest
from core.constants import UserRole

class StudentRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ("username", "email", "password")

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"],
            role=UserRole.STUDENT
        )
        return user



class HostRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = HostRequest
        fields = "__all__"
        read_only_fields = ['user', 'status']
