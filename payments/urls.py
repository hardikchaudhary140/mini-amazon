from django.urls import path
from .views import payment_history_page
from .views import payment_page


urlpatterns = [

    path('page/', payment_page),
    path('history/', payment_history_page),

]