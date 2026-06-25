from django.shortcuts import render
from django.shortcuts import redirect

from django.contrib.auth.decorators import login_required

from cart.models import Cart
from cart.models import CartItem

from orders.models import Order
from orders.models import OrderItem

from .models import Payment


@login_required
def payment_page(request):

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    if not cart:

        return redirect('/cart/page/')

    cart_items = CartItem.objects.filter(
        cart=cart
    )

    if not cart_items.exists():

        return redirect('/cart/page/')

    grand_total = 0

    for item in cart_items:

        grand_total += item.total

    if request.method == 'POST':

        payment_method = request.POST.get(
            'payment_method'
        )

        order = Order.objects.create(
            user=request.user,
            grand_total=grand_total
        )

        for item in cart_items:

            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity
            )

        Payment.objects.create(
            user=request.user,
            order=order,
            payment_method=payment_method,
            payment_status='SUCCESS'
        )

        cart_items.delete()

        return redirect('/orders/page/')

    context = {
        'cart_items': cart_items,
        'grand_total': grand_total
    }

    return render(
        request,
        'payments/payment.html',
        context
    )


@login_required
def payment_history_page(request):

    payments = Payment.objects.filter(
        user=request.user
    ).order_by('-id')

    context = {
        'payments': payments
    }

    return render(
        request,
        'payments/payment_history.html',
        context
    )