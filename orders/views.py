from django.shortcuts import render
from django.shortcuts import redirect

from django.contrib.auth.decorators import login_required

from cart.models import Cart
from cart.models import CartItem

from .models import Order
from .models import OrderItem


@login_required
def create_order_page(request):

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

    cart_items.delete()

    return redirect('/orders/page/')


@login_required
def orders_page(request):

    orders = Order.objects.filter(
        user=request.user
    ).order_by('-id')

    context = {
        'orders': orders
    }

    return render(
        request,
        'orders/orders.html',
        context
    )


@login_required
def order_details_page(request, id):

    order = Order.objects.get(
        id=id,
        user=request.user
    )

    order_items = OrderItem.objects.filter(
        order=order
    )

    context = {
        'order': order,
        'order_items': order_items
    }

    return render(
        request,
        'orders/order_details.html',
        context
    )