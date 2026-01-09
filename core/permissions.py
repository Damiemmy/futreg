from rest_framework.permissions import BasePermission
from .constants import UserRole

class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == UserRole.STUDENT

class IsAdviser(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == UserRole.ADVISER

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == UserRole.ADMIN
