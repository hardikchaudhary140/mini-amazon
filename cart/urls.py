from django.urls import path

from .views import (
    cart_page,
    add_to_cart_page,
    delete_cart_page,
    increase_quantity,
    decrease_quantity,
    AddToCartAPIView,
    CartItemListAPIView,
    UpdateCartItemAPIView,
    DeleteCartItemAPIView,
)

urlpatterns = [

    path(
        'page/',
        cart_page
    ),

    path(
        'add-page/<uuid:product_id>/',
        add_to_cart_page
    ),

    path(
        'add/',
        AddToCartAPIView.as_view()
    ),

    path(
        '',
        CartItemListAPIView.as_view()
    ),

    path(
        'update/<int:pk>/',
        UpdateCartItemAPIView.as_view()
    ),

    path(
        'delete/<int:pk>/',
        DeleteCartItemAPIView.as_view()
    ),

    path(
        'delete-page/<int:pk>/',
        delete_cart_page
    ),

    path(
        'increase/<int:pk>/',
        increase_quantity
    ),

    path(
        'decrease/<int:pk>/',
        decrease_quantity
    ),
]