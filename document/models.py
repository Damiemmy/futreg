from django.db import models
from core.models import User

# Create your models here.

# class Department(models.Model):
#     name=models.CharField(max_length=50)

class Document(models.Model):
    name=models.CharField(max_length=50)
    student=models.ForeignKey(User,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='image/documents')
    file=models.FileField(upload_to='image/documents')
    created_at=models.DateTimeField(auto_now_add=True)
    modified_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name}-{self.student}"