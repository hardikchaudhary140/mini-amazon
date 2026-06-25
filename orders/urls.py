from django.urls import path

from .views import create_order_page
from .views import orders_page
from .views import order_details_page


urlpatterns = [

    path(
        'create-page/',
        create_order_page
    ),

    path(
        'page/',
        orders_page
    ),
    path(
    'details/<int:id>/',
    order_details_page
),

]