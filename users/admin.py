from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    model = User

    fieldsets = UserAdmin.fieldsets + (
        ("License info", {
            "fields": ("license_number", "license_issue_date", "license_expiry_date")
        }),
    )


admin.site.register(User, CustomUserAdmin)