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
    is_host_approved=models.BooleanField(default=False)
    user_message=models.TextField(blank=True,null=True)
    def is_student(self):
        return self.role == UserRole.STUDENT

    def is_adviser(self):
        return self.role == UserRole.ADVISER

    def is_admin(self):
        return self.role == UserRole.ADMIN

class HostRequest(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=20,choices=(
        ("pending","Pending"),
        ("rejected","Rejected"),
        ("approved","Approved"),
        ),default='pending')
    created_at=models.DateTimeField(auto_now_add=True)
    reason = models.TextField(null=True,blank=True)
    id_document = models.FileField(upload_to='documents/',null=True,blank=True)
    reasons=models.TextField(blank=True,null=True)

    def save(self, *args, **kwargs):
        # Check previous status
        if self.pk:
            old = HostRequest.objects.get(pk=self.pk)

            # If status changed to approved
            if old.status != 'approved' and self.status == 'approved':
                self.user.role = 'adviser'
                self.user.is_host_approved = True
                self.user.user_message=self.reasons
                self.user.save()
            if old.status!='rejected' and self.status=='rejected':
                self.user.role='student'
                self.user.is_host_approved=False
                self.user.user_message=self.reasons
                self.user.save()
                self.delete()
                


        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username}-{self.status}"