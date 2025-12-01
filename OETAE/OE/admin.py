from django.contrib import admin
from .models import WebsiteUser

@admin.register(WebsiteUser)
class WebsiteUserAdmin(admin.ModelAdmin):
    list_display = ("username", "email", "created_at")
