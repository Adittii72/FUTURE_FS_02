from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from django.db import transaction
from datetime import datetime, timedelta
from .models import Order, OrderItem
from cart.models import Cart
from accounts.models import Address
from .serializers import OrderSerializer, CheckoutSerializer


class CheckoutView(APIView):
    """Process checkout and create order"""
    permission_classes = (IsAuthenticated,)

    @transaction.atomic
    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get user cart
        try:
            cart = Cart.objects.get(user=request.user)
        except Cart.DoesNotExist:
            return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        
        if not cart.items.exists():
            return Response({'error': 'Cart is empty'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Validate addresses
        shipping_address = get_object_or_404(
            Address,
            id=serializer.validated_data['shipping_address_id'],
            user=request.user
        )
        billing_address = get_object_or_404(
            Address,
            id=serializer.validated_data['billing_address_id'],
            user=request.user
        )
        
        # Validate stock for all items
        for cart_item in cart.items.all():
            if cart_item.variant.stock < cart_item.quantity:
                return Response({
                    'error': f'Insufficient stock for {cart_item.variant.product.title}',
                    'product': cart_item.variant.product.title,
                    'available_stock': cart_item.variant.stock,
                    'requested': cart_item.quantity
                }, status=status.HTTP_400_BAD_REQUEST)
        
        # Calculate totals
        subtotal_paise = cart.subtotal_paise
        tax_paise = int(subtotal_paise * 0.18)  # 18% GST
        
        # Shipping calculation
        shipping_method = serializer.validated_data['shipping_method']
        if cart.subtotal >= 7500:
            shipping_paise = 0
        elif shipping_method == 'express':
            shipping_paise = 20000  # ₹200
        else:
            shipping_paise = 10000  # ₹100
        
        # Discount (coupon simulation)
        discount_paise = 0
        coupon_code = serializer.validated_data.get('coupon_code', '')
        if coupon_code == 'WELCOME10':
            discount_paise = int(subtotal_paise * 0.10)
        
        total_paise = subtotal_paise + tax_paise + shipping_paise - discount_paise
        
        # Calculate delivery estimate
        if shipping_method == 'express':
            estimated_delivery = datetime.now().date() + timedelta(days=2)
        else:
            estimated_delivery = datetime.now().date() + timedelta(days=5)
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            subtotal_paise=subtotal_paise,
            tax_paise=tax_paise,
            shipping_paise=shipping_paise,
            discount_paise=discount_paise,
            total_paise=total_paise,
            shipping_method=shipping_method,
            shipping_address=shipping_address,
            billing_address=billing_address,
            estimated_delivery=estimated_delivery,
            payment_method=serializer.validated_data['payment_method'],
            payment_status='completed',
            status='confirmed'
        )
        
        # Create order items and decrement stock
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                variant=cart_item.variant,
                product_title=cart_item.variant.product.title,
                product_size=cart_item.variant.size,
                product_color=cart_item.variant.color,
                quantity=cart_item.quantity,
                price_paise=cart_item.variant.price_paise
            )
            
            # Decrement stock
            cart_item.variant.stock -= cart_item.quantity
            cart_item.variant.save()
        
        # Clear cart
        cart.items.all().delete()
        
        return Response({
            'message': 'Order placed successfully',
            'order': OrderSerializer(order).data
        }, status=status.HTTP_201_CREATED)


class OrderListView(generics.ListAPIView):
    """List user orders"""
    permission_classes = (IsAuthenticated,)
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')


class OrderDetailView(generics.RetrieveAPIView):
    """Get order details"""
    permission_classes = (IsAuthenticated,)
    serializer_class = OrderSerializer

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).prefetch_related('items')

    def get_object(self):
        order_id = self.kwargs.get('order_id')
        return get_object_or_404(self.get_queryset(), order_id=order_id)


class DeliveryEstimateView(APIView):
    """Get delivery estimate"""
    permission_classes = (IsAuthenticated,)

    def get(self, request):
        zip_code = request.query_params.get('zip')
        shipping_method = request.query_params.get('shipping_method', 'standard')
        
        # Simple simulation based on shipping method
        if shipping_method == 'express':
            days = 2
            cost_paise = 20000
        else:
            days = 5
            cost_paise = 10000
        
        estimated_date = datetime.now().date() + timedelta(days=days)
        
        return Response({
            'estimated_delivery': estimated_date.isoformat(),
            'days': days,
            'shipping_cost_paise': cost_paise,
            'shipping_cost': cost_paise / 100.0,
            'currency': 'INR'
        })
