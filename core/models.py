from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models
from .constants import UserRole

class User(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=UserRole.CHOICES,
        default=UserRole.STUDENT
    )

    def is_student(self):
        return self.role == UserRole.STUDENT

    def is_adviser(self):
        return self.role == UserRole.ADVISER

    def is_admin(self):
        return self.role == UserRole.ADMIN
