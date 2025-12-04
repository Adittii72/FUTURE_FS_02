from django.contrib import admin
from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user', 'item_count', 'subtotal', 'created_at']
    search_fields = ['user__email']
    ordering = ['-updated_at']
    inlines = [CartItemInline]
