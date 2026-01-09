from django.urls import path
from . import views

from rest_framework import generics, permissions
from .serializers import StudentRegisterSerializer

class StudentRegisterView(generics.CreateAPIView):
    serializer_class = StudentRegisterSerializer
    permission_classes = [permissions.AllowAny]
