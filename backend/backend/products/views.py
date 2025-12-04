from rest_framework import generics, filters, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from django.db.models import Q
from .models import Product, Review, ProductVariant
from .serializers import (
    ProductListSerializer, ProductDetailSerializer, ReviewSerializer
)


class ProductListView(generics.ListAPIView):
    """List products with filters and pagination"""
    permission_classes = (AllowAny,)
    serializer_class = ProductListSerializer
    
    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).prefetch_related('images', 'variants')
        
        # Search query
        q = self.request.query_params.get('q', '')
        if q:
            queryset = queryset.filter(
                Q(title__icontains=q) | 
                Q(description__icontains=q) |
                Q(tags__icontains=q)
            )
        
        # Category filter
        category = self.request.query_params.get('category', '')
        if category:
            queryset = queryset.filter(category=category)
        
        # Price range filter
        min_price = self.request.query_params.get('min_price', '')
        max_price = self.request.query_params.get('max_price', '')
        if min_price:
            queryset = queryset.filter(base_price_paise__gte=int(float(min_price) * 100))
        if max_price:
            queryset = queryset.filter(base_price_paise__lte=int(float(max_price) * 100))
        
        # Size filter
        size = self.request.query_params.get('size', '')
        if size:
            queryset = queryset.filter(variants__size=size).distinct()
        
        # Color filter
        color = self.request.query_params.get('color', '')
        if color:
            queryset = queryset.filter(variants__color__iexact=color).distinct()
        
        # Rating filter
        min_rating = self.request.query_params.get('min_rating', '')
        if min_rating:
            queryset = queryset.filter(rating__gte=float(min_rating))
        
        # Sorting
        sort = self.request.query_params.get('sort', '')
        if sort == 'price_low':
            queryset = queryset.order_by('base_price_paise')
        elif sort == 'price_high':
            queryset = queryset.order_by('-base_price_paise')
        elif sort == 'rating':
            queryset = queryset.order_by('-rating')
        elif sort == 'newest':
            queryset = queryset.order_by('-created_at')
        elif sort == 'popularity':
            queryset = queryset.order_by('-rating_count')
        else:
            queryset = queryset.order_by('-created_at')
        
        return queryset

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        
        # Pagination
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            response = self.get_paginated_response(serializer.data)
            
            # Add meta information
            response.data['meta'] = {
                'page': int(request.query_params.get('page', 1)),
                'per_page': self.paginator.page_size,
                'total_pages': self.paginator.page.paginator.num_pages,
                'total_items': self.paginator.page.paginator.count,
            }
            return response

        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class ProductDetailView(generics.RetrieveAPIView):
    """Get product details"""
    permission_classes = (AllowAny,)
    serializer_class = ProductDetailSerializer
    queryset = Product.objects.filter(is_active=True).prefetch_related('images', 'variants')


class RelatedProductsView(generics.ListAPIView):
    """Get related products"""
    permission_classes = (AllowAny,)
    serializer_class = ProductListSerializer

    def get_queryset(self):
        product_id = self.kwargs.get('pk')
        try:
            product = Product.objects.get(id=product_id)
            # Get products from same category, exclude current product
            queryset = Product.objects.filter(
                category=product.category,
                is_active=True
            ).exclude(id=product_id).prefetch_related('images')[:8]
            return queryset
        except Product.DoesNotExist:
            return Product.objects.none()


class SearchSuggestionsView(APIView):
    """Get search suggestions"""
    permission_classes = (AllowAny,)

    def get(self, request):
        q = request.query_params.get('q', '')
        if len(q) < 2:
            return Response([])
        
        products = Product.objects.filter(
            Q(title__icontains=q) | Q(tags__icontains=q),
            is_active=True
        )[:10]
        
        suggestions = [{'id': p.id, 'title': p.title} for p in products]
        return Response(suggestions)


class ReviewListCreateView(generics.ListCreateAPIView):
    """List and create reviews"""
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_id = self.kwargs.get('product_id')
        return Review.objects.filter(product_id=product_id)

    def perform_create(self, serializer):
        product_id = self.kwargs.get('product_id')
        serializer.save(product_id=product_id)


class StockCheckView(APIView):
    """Check stock for a variant"""
    permission_classes = (AllowAny,)

    def get(self, request):
        product_id = request.query_params.get('product_id')
        size = request.query_params.get('size')
        color = request.query_params.get('color')
        
        if not all([product_id, size, color]):
            return Response({'error': 'Missing parameters'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            variant = ProductVariant.objects.get(
                product_id=product_id,
                size=size,
                color=color,
                is_active=True
            )
            return Response({
                'variant_id': variant.id,
                'stock': variant.stock,
                'stock_status': variant.stock_status,
                'price_paise': variant.price_paise,
                'price': variant.price
            })
        except ProductVariant.DoesNotExist:
            return Response({'error': 'Variant not found'}, status=status.HTTP_404_NOT_FOUND)


class FeaturedProductsView(generics.ListAPIView):
    """Get featured products"""
    permission_classes = (AllowAny,)
    serializer_class = ProductListSerializer
    queryset = Product.objects.filter(is_active=True, is_featured=True).prefetch_related('images')[:12]
