from django.contrib import admin
from core.models import User,HostRequest

class ProfileAdmin(admin.ModelAdmin):
    list_display = ['username']

class ProfileHostRequests(admin.ModelAdmin):
    list_display=['user','status','created_at']
    list_filter=['status']

admin.site.register(User,ProfileAdmin)

admin.site.register(HostRequest,ProfileHostRequests)

