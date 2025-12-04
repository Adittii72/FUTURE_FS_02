from rest_framework import serializers
from .models import Cart, CartItem
from products.serializers import ProductVariantSerializer


class CartItemSerializer(serializers.ModelSerializer):
    """Cart item serializer"""
    variant = ProductVariantSerializer(read_only=True)
    variant_id = serializers.IntegerField(write_only=True)
    total = serializers.SerializerMethodField()
    total_paise = serializers.ReadOnlyField()
    product_title = serializers.CharField(source='variant.product.title', read_only=True)
    product_image = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ['id', 'variant', 'variant_id', 'quantity', 'total_paise', 
                  'total', 'product_title', 'product_image', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_total(self, obj):
        return obj.total

    def get_product_image(self, obj):
        primary = obj.variant.product.images.filter(is_primary=True).first()
        if primary:
            return primary.image_url
        first_image = obj.variant.product.images.first()
        return first_image.image_url if first_image else None


class CartSerializer(serializers.ModelSerializer):
    """Cart serializer"""
    items = CartItemSerializer(many=True, read_only=True)
    subtotal = serializers.SerializerMethodField()
    subtotal_paise = serializers.ReadOnlyField()
    item_count = serializers.ReadOnlyField()
    tax = serializers.SerializerMethodField()
    shipping = serializers.SerializerMethodField()
    total = serializers.SerializerMethodField()
    currency = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ['id', 'items', 'subtotal_paise', 'subtotal', 'tax', 'shipping', 
                  'total', 'item_count', 'currency', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_subtotal(self, obj):
        return obj.subtotal

    def get_tax(self, obj):
        # 18% GST
        return round(obj.subtotal * 0.18, 2)

    def get_shipping(self, obj):
        # Free shipping over ₹7500, else ₹100
        if obj.subtotal >= 7500:
            return 0.0
        return 100.0

    def get_total(self, obj):
        subtotal = obj.subtotal
        tax = self.get_tax(obj)
        shipping = self.get_shipping(obj)
        return round(subtotal + tax + shipping, 2)

    def get_currency(self, obj):
        return "INR"


class AddToCartSerializer(serializers.Serializer):
    """Add to cart serializer"""
    variant_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1, default=1)


class MergeCartSerializer(serializers.Serializer):
    """Merge guest cart serializer"""
    items = serializers.ListField(
        child=serializers.DictField(
            child=serializers.IntegerField()
        )
    )
