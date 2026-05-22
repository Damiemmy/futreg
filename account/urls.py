from django.urls import path
from .views import StudentRegisterView,AssignUserRole,HostRequestViewSet
from rest_framework.routers import DefaultRouter

router=DefaultRouter()
router.register('roles',AssignUserRole,basename='roles')
router.register('host-requests', HostRequestViewSet, basename='host-requests')

urlpatterns=[
    path('register/',StudentRegisterView.as_view(), name='register'),
]

urlpatterns += router.urls

