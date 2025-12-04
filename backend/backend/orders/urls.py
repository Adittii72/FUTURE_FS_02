from django.urls import path
from .views import (
    CheckoutView, OrderListView, OrderDetailView, DeliveryEstimateView
)

urlpatterns = [
    path('checkout/', CheckoutView.as_view(), name='checkout'),
    path('', OrderListView.as_view(), name='order_list'),
    path('<uuid:order_id>/', OrderDetailView.as_view(), name='order_detail'),
    path('delivery/estimate/', DeliveryEstimateView.as_view(), name='delivery_estimate'),
]
