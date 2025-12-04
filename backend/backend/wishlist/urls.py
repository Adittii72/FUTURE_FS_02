from django.urls import path
from .views import (
    WishlistListView, WishlistAddView, WishlistRemoveView, WishlistCheckView
)

urlpatterns = [
    path('', WishlistListView.as_view(), name='wishlist_list'),
    path('add/', WishlistAddView.as_view(), name='wishlist_add'),
    path('<int:product_id>/', WishlistRemoveView.as_view(), name='wishlist_remove'),
    path('<int:product_id>/check/', WishlistCheckView.as_view(), name='wishlist_check'),
]
