from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['product_title', 'product_size', 'product_color', 'quantity', 'price_paise']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_id', 'user', 'status', 'total', 'payment_status', 'created_at']
    list_filter = ['status', 'payment_status', 'shipping_method', 'created_at']
    search_fields = ['order_id', 'user__email', 'tracking_number']
    ordering = ['-created_at']
    readonly_fields = ['order_id', 'created_at', 'updated_at']
    inlines = [OrderItemInline]
