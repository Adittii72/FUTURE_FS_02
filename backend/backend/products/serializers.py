from rest_framework import serializers
from .models import Product, ProductImage, ProductVariant, Review


class ProductImageSerializer(serializers.ModelSerializer):
    """Product image serializer"""
    class Meta:
        model = ProductImage
        fields = ['id', 'image_url', 'alt_text', 'is_primary', 'order']


class ProductVariantSerializer(serializers.ModelSerializer):
    """Product variant serializer"""
    price = serializers.SerializerMethodField()
    stock_status = serializers.ReadOnlyField()

    class Meta:
        model = ProductVariant
        fields = ['id', 'size', 'color', 'color_hex', 'sku', 'price_paise', 
                  'price', 'stock', 'stock_status', 'is_active']

    def get_price(self, obj):
        return obj.price


class ProductListSerializer(serializers.ModelSerializer):
    """Product list serializer (minimal fields)"""
    price = serializers.SerializerMethodField()
    price_paise = serializers.IntegerField(source='base_price_paise', read_only=True)
    primary_image = serializers.SerializerMethodField()
    images = serializers.SerializerMethodField()
    stock_status = serializers.SerializerMethodField()
    sizes = serializers.SerializerMethodField()
    colors = serializers.SerializerMethodField()
    stock_by_variant = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'slug', 'title', 'category', 'sub_category', 'brand',
                  'price', 'price_paise', 'currency', 'rating', 'rating_count', 
                  'primary_image', 'images', 'sizes', 'colors', 'stock_by_variant',
                  'stock_status', 'is_featured', 'tags', 'created_at']

    def get_price(self, obj):
        return obj.price

    def get_primary_image(self, obj):
        primary = obj.images.filter(is_primary=True).first()
        if primary:
            return primary.image_url
        first_image = obj.images.first()
        return first_image.image_url if first_image else None

    def get_images(self, obj):
        return [img.image_url for img in obj.images.all()[:5]]

    def get_stock_status(self, obj):
        return obj.get_stock_status()

    def get_sizes(self, obj):
        return list(obj.variants.filter(is_active=True).values_list('size', flat=True).distinct())

    def get_colors(self, obj):
        return list(obj.variants.filter(is_active=True).values_list('color', flat=True).distinct())

    def get_stock_by_variant(self, obj):
        variants = obj.variants.filter(is_active=True)
        return {f"{v.size}_{v.color}": v.stock for v in variants}


class ProductDetailSerializer(serializers.ModelSerializer):
    """Product detail serializer (full fields)"""
    price = serializers.SerializerMethodField()
    price_paise = serializers.IntegerField(source='base_price_paise', read_only=True)
    images = serializers.SerializerMethodField()
    variants = ProductVariantSerializer(many=True, read_only=True)
    stock_status = serializers.SerializerMethodField()
    sizes = serializers.SerializerMethodField()
    colors = serializers.SerializerMethodField()
    stock_by_variant = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = ['id', 'slug', 'title', 'description', 'category', 'sub_category',
                  'brand', 'price', 'price_paise', 'currency', 'rating', 'rating_count', 
                  'tags', 'images', 'sizes', 'colors', 'stock_by_variant', 'variants', 
                  'stock_status', 'is_featured', 'created_at', 'updated_at']

    def get_price(self, obj):
        return obj.price

    def get_images(self, obj):
        return [img.image_url for img in obj.images.all()]

    def get_stock_status(self, obj):
        return obj.get_stock_status()

    def get_sizes(self, obj):
        return list(obj.variants.filter(is_active=True).values_list('size', flat=True).distinct())

    def get_colors(self, obj):
        return list(obj.variants.filter(is_active=True).values_list('color', flat=True).distinct())

    def get_stock_by_variant(self, obj):
        variants = obj.variants.filter(is_active=True)
        return {f"{v.size}_{v.color}": v.stock for v in variants}


class ReviewSerializer(serializers.ModelSerializer):
    """Review serializer"""
    user_name = serializers.CharField(source='user.first_name', read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Review
        fields = ['id', 'product', 'user', 'user_name', 'user_email', 'rating', 
                  'title', 'comment', 'is_verified_purchase', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'is_verified_purchase', 'created_at', 'updated_at']

    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)
