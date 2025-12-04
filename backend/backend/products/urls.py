from django.urls import path
from .views import (
    ProductListView, ProductDetailView, RelatedProductsView,
    SearchSuggestionsView, ReviewListCreateView, StockCheckView,
    FeaturedProductsView
)

urlpatterns = [
    path('', ProductListView.as_view(), name='product_list'),
    path('featured/', FeaturedProductsView.as_view(), name='featured_products'),
    path('search-suggestions/', SearchSuggestionsView.as_view(), name='search_suggestions'),
    path('stock-check/', StockCheckView.as_view(), name='stock_check'),
    path('<int:pk>/', ProductDetailView.as_view(), name='product_detail'),
    path('<int:pk>/related/', RelatedProductsView.as_view(), name='related_products'),
    path('<int:product_id>/reviews/', ReviewListCreateView.as_view(), name='product_reviews'),
]
