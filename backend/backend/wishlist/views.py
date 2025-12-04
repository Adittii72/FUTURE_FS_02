from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Wishlist
from products.models import Product
from .serializers import WishlistSerializer


class WishlistListView(generics.ListAPIView):
    """List user wishlist"""
    permission_classes = (IsAuthenticated,)
    serializer_class = WishlistSerializer

    def get_queryset(self):
        return Wishlist.objects.filter(user=self.request.user).select_related('product')


class WishlistAddView(APIView):
    """Add product to wishlist"""
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        product_id = request.data.get('product_id')
        if not product_id:
            return Response({'error': 'product_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            product = Product.objects.get(id=product_id, is_active=True)
        except Product.DoesNotExist:
            return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)
        
        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )
        
        if created:
            return Response({
                'message': 'Product added to wishlist',
                'wishlist_item': WishlistSerializer(wishlist_item).data
            }, status=status.HTTP_201_CREATED)
        else:
            return Response({
                'message': 'Product already in wishlist',
                'wishlist_item': WishlistSerializer(wishlist_item).data
            })


class WishlistRemoveView(APIView):
    """Remove product from wishlist"""
    permission_classes = (IsAuthenticated,)

    def delete(self, request, product_id):
        wishlist_item = get_object_or_404(
            Wishlist,
            user=request.user,
            product_id=product_id
        )
        wishlist_item.delete()
        
        return Response({
            'message': 'Product removed from wishlist'
        }, status=status.HTTP_200_OK)


class WishlistCheckView(APIView):
    """Check if product is in wishlist"""
    permission_classes = (IsAuthenticated,)

    def get(self, request, product_id):
        exists = Wishlist.objects.filter(
            user=request.user,
            product_id=product_id
        ).exists()
        
        return Response({'in_wishlist': exists})
