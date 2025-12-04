from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Address


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'username', 'first_name', 'last_name', 'theme_preference', 'onboarding_completed', 'is_staff']
    list_filter = ['is_staff', 'is_superuser', 'theme_preference', 'onboarding_completed']
    search_fields = ['email', 'username', 'first_name', 'last_name']
    ordering = ['-date_joined']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('phone', 'theme_preference', 'onboarding_completed', 'preferred_category')}),
    )


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'city', 'state', 'is_default', 'address_type']
    list_filter = ['is_default', 'address_type', 'state']
    search_fields = ['user__email', 'full_name', 'city']
    ordering = ['-created_at']
