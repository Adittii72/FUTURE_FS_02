from django.urls import path
from .views import (
    CartView, AddToCartView, CartItemUpdateView,
    CartItemDeleteView, MergeCartView, ClearCartView
)

urlpatterns = [
    path('', CartView.as_view(), name='cart'),
    path('items/', AddToCartView.as_view(), name='add_to_cart'),
    path('items/<int:pk>/', CartItemUpdateView.as_view(), name='update_cart_item'),
    path('items/<int:pk>/delete/', CartItemDeleteView.as_view(), name='delete_cart_item'),
    path('merge/', MergeCartView.as_view(), name='merge_cart'),
    path('clear/', ClearCartView.as_view(), name='clear_cart'),
]
