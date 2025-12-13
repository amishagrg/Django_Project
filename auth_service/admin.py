# auth_service/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Profile

admin.site.register(Profile)


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser

    # fields to display in the list view
    list_display = ("email", "is_staff", "is_active")

    # fields for ordering
    ordering = ("email",)

    # add_fieldsets for creating new users
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2", "is_staff", "is_active"),
            },
        ),
    )

    # fieldsets for editing existing users
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        (
            "Permissions",
            {"fields": ("is_staff", "is_active", "groups", "user_permissions")},
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )