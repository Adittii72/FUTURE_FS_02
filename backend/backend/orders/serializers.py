from rest_framework import serializers
from .models import Order, OrderItem
from accounts.serializers import AddressSerializer
from datetime import datetime, timedelta


class OrderItemSerializer(serializers.ModelSerializer):
    """Order item serializer"""
    price = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()

    class Meta:
        model = OrderItem
        fields = ['id', 'product_title', 'product_size', 'product_color', 
                  'quantity', 'price_paise', 'price', 'total_paise', 'total']

    def get_price(self, obj):
        return obj.price

    def get_total(self, obj):
        return obj.total


class OrderSerializer(serializers.ModelSerializer):
    """Order serializer"""
    items = OrderItemSerializer(many=True, read_only=True)
    shipping_address = AddressSerializer(read_only=True)
    billing_address = AddressSerializer(read_only=True)
    subtotal = serializers.SerializerMethodField()
    tax = serializers.SerializerMethodField()
    shipping = serializers.SerializerMethodField()
    discount = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()
    currency = serializers.SerializerMethodField()

    class Meta:
        model = Order
        fields = ['id', 'order_id', 'status', 'items', 'subtotal_paise', 'subtotal', 
                  'tax_paise', 'tax', 'shipping_paise', 'shipping', 'discount_paise', 
                  'discount', 'total_paise', 'total', 'shipping_method', 
                  'shipping_address', 'billing_address', 'estimated_delivery', 
                  'delivered_at', 'payment_method', 'payment_status', 
                  'tracking_number', 'currency', 'created_at', 'updated_at']
        read_only_fields = ['id', 'order_id', 'created_at', 'updated_at']

    def get_subtotal(self, obj):
        return obj.subtotal

    def get_tax(self, obj):
        return obj.tax

    def get_shipping(self, obj):
        return obj.shipping

    def get_discount(self, obj):
        return obj.discount

    def get_total(self, obj):
        return obj.total

    def get_currency(self, obj):
        return "INR"


class CheckoutSerializer(serializers.Serializer):
    """Checkout serializer"""
    shipping_address_id = serializers.IntegerField()
    billing_address_id = serializers.IntegerField(required=False)
    shipping_method = serializers.ChoiceField(choices=['standard', 'express'], default='standard')
    payment_method = serializers.CharField(default='card')
    coupon_code = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        # If billing address not provided, use shipping address
        if 'billing_address_id' not in attrs:
            attrs['billing_address_id'] = attrs['shipping_address_id']
        return attrs
