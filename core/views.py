from django.shortcuts import redirect


def home(request):

    if request.user.is_authenticated:
        return redirect('/products/page/')

    return redirect('/users/login-page/')