from django.urls import path

from .views import (
    RegisterAPIView,
    LoginAPIView,
    register_page,
    login_page,
    logout_page,
)

from rest_framework_simplejwt.views import (
    TokenRefreshView,
)


urlpatterns = [

    # FRONTEND REGISTER PAGE
    path(
        'register-page/',
        register_page
    ),

    # FRONTEND LOGIN PAGE
    path(
        'login-page/',
        login_page
    ),

    # LOGOUT
    path(
        'logout-page/',
        logout_page
    ),

    # REGISTER API
    path(
        'register/',
        RegisterAPIView.as_view()
    ),

    # LOGIN API
    path(
        'login/',
        LoginAPIView.as_view()
    ),

    # REFRESH TOKEN
    path(
        'refresh/',
        TokenRefreshView.as_view()
    ),

]