from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from .models import Cart, CartItem
from products.models import ProductVariant
from .serializers import CartSerializer, CartItemSerializer, AddToCartSerializer, MergeCartSerializer


class CartView(APIView):
    """Get user cart"""
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)


class AddToCartView(APIView):
    """Add item to cart"""
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        serializer = AddToCartSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        variant_id = serializer.validated_data['variant_id']
        quantity = serializer.validated_data['quantity']
        
        # Get or create cart
        cart, created = Cart.objects.get_or_create(user=request.user)
        
        # Get variant
        try:
            variant = ProductVariant.objects.get(id=variant_id, is_active=True)
        except ProductVariant.DoesNotExist:
            return Response({'error': 'Product variant not found'}, status=status.HTTP_404_NOT_FOUND)
        
        # Check stock
        if variant.stock < quantity:
            return Response({
                'error': 'Insufficient stock',
                'available_stock': variant.stock
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Add or update cart item
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            variant=variant,
            defaults={'quantity': quantity}
        )
        
        if not created:
            # Update quantity
            new_quantity = cart_item.quantity + quantity
            if variant.stock < new_quantity:
                return Response({
                    'error': 'Insufficient stock',
                    'available_stock': variant.stock,
                    'current_in_cart': cart_item.quantity
                }, status=status.HTTP_400_BAD_REQUEST)
            cart_item.quantity = new_quantity
            cart_item.save()
        
        return Response({
            'message': 'Item added to cart',
            'cart': CartSerializer(cart).data
        }, status=status.HTTP_201_CREATED)


class CartItemUpdateView(APIView):
    """Update cart item quantity"""
    permission_classes = (IsAuthenticated,)

    def put(self, request, pk):
        cart = get_object_or_404(Cart, user=request.user)
        cart_item = get_object_or_404(CartItem, id=pk, cart=cart)
        
        quantity = request.data.get('quantity')
        if not quantity or quantity < 1:
            return Response({'error': 'Invalid quantity'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Check stock
        if cart_item.variant.stock < quantity:
            return Response({
                'error': 'Insufficient stock',
                'available_stock': cart_item.variant.stock
            }, status=status.HTTP_400_BAD_REQUEST)
        
        cart_item.quantity = quantity
        cart_item.save()
        
        return Response({
            'message': 'Cart item updated',
            'cart': CartSerializer(cart).data
        })


class CartItemDeleteView(APIView):
    """Remove item from cart"""
    permission_classes = (IsAuthenticated,)

    def delete(self, request, pk):
        cart = get_object_or_404(Cart, user=request.user)
        cart_item = get_object_or_404(CartItem, id=pk, cart=cart)
        cart_item.delete()
        
        return Response({
            'message': 'Item removed from cart',
            'cart': CartSerializer(cart).data
        })


class MergeCartView(APIView):
    """Merge guest cart with user cart after login"""
    permission_classes = (IsAuthenticated,)

    def post(self, request):
        serializer = MergeCartSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        cart, created = Cart.objects.get_or_create(user=request.user)
        guest_items = serializer.validated_data['items']
        
        for item in guest_items:
            variant_id = item.get('variant_id')
            quantity = item.get('quantity', 1)
            
            try:
                variant = ProductVariant.objects.get(id=variant_id, is_active=True)
                cart_item, created = CartItem.objects.get_or_create(
                    cart=cart,
                    variant=variant,
                    defaults={'quantity': quantity}
                )
                
                if not created:
                    # Merge quantities
                    cart_item.quantity += quantity
                    if cart_item.quantity > variant.stock:
                        cart_item.quantity = variant.stock
                    cart_item.save()
            except ProductVariant.DoesNotExist:
                continue
        
        return Response({
            'message': 'Cart merged successfully',
            'cart': CartSerializer(cart).data
        })


class ClearCartView(APIView):
    """Clear all items from cart"""
    permission_classes = (IsAuthenticated,)

    def delete(self, request):
        cart = get_object_or_404(Cart, user=request.user)
        cart.items.all().delete()
        
        return Response({
            'message': 'Cart cleared',
            'cart': CartSerializer(cart).data
        })
