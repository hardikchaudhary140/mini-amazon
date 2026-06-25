from django.urls import path

from .views import (
    ProductListCreateAPIView,
    ProductDetailAPIView,
    product_page
)

urlpatterns = [

    path(
        'page/',
        product_page
    ),

    path(
        '',
        ProductListCreateAPIView.as_view()
    ),

    path(
        '<uuid:pk>/',
        ProductDetailAPIView.as_view()
    ),
]