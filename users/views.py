from django.shortcuts import render
from django.shortcuts import redirect

from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import RegisterSerializer


# =====================================
# FRONTEND REGISTER PAGE
# =====================================
def register_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            context = {
                'error': 'Username already exists'
            }

            return render(
                request,
                'users/register.html',
                context
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/users/login-page/')

    return render(
        request,
        'users/register.html'
    )


# =====================================
# FRONTEND LOGIN PAGE
# =====================================
def login_page(request):

    if request.method == 'POST':

        username = request.POST.get('username')

        password = request.POST.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return redirect('/products/page/')

        context = {
            'error': 'Invalid username or password'
        }

        return render(
            request,
            'users/login.html',
            context
        )

    return render(
        request,
        'users/login.html'
    )


# =====================================
# LOGOUT
# =====================================
def logout_page(request):

    logout(request)

    return redirect('/users/login-page/')


# =====================================
# REGISTER API
# =====================================
class RegisterAPIView(APIView):

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# =====================================
# LOGIN API
# =====================================
class LoginAPIView(APIView):

    def post(self, request):

        username = request.data.get('username')

        password = request.data.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            refresh = RefreshToken.for_user(user)

            return Response({

                'refresh': str(refresh),
                'access': str(refresh.access_token),

            })

        return Response(
            {'error': 'Invalid credentials'},
            status=status.HTTP_401_UNAUTHORIZED
        )