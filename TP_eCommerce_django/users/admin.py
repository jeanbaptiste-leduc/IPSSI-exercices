from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("id", "last_name", "first_name", "email", "department", "job_title")
    search_fields = ("last_name", "first_name", "email")
    list_filter = ("department",)
