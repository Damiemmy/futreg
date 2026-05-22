from rest_framework.permissions import BasePermission
from .constants import UserRole

class ADVISER(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == UserRole.ADVISER

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == UserRole.ADMIN

class IsOwnerOrAdviser(BasePermission):
    def has_permission(self, request, view,obj):
        if request.user.is_authenticated and request.user.role == UserRole.ADMIN:
            return True

        return obj.user=request.user


        


