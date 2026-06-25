from django.shortcuts import render, redirect

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from products.models import Product

from .models import Cart, CartItem
from .serializers import CartItemSerializer


# =====================================
# FRONTEND CART PAGE
# =====================================
def cart_page(request):

    if not request.user.is_authenticated:

        return redirect('/users/login-page/')

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    if not cart:

        context = {
            'cart_items': [],
            'grand_total': 0
        }

        return render(
            request,
            'cart/cart_list.html',
            context
        )

    cart_items = CartItem.objects.filter(
        cart=cart
    )

    grand_total = 0

    for item in cart_items:

        grand_total += item.total

    context = {
        'cart_items': cart_items,
        'grand_total': grand_total
    }

    return render(
        request,
        'cart/cart_list.html',
        context
    )


# =====================================
# DELETE ITEM FRONTEND
# =====================================
def delete_cart_page(request, pk):

    try:

        cart_item = CartItem.objects.get(
            id=pk,
            cart__user=request.user
        )

    except CartItem.DoesNotExist:

        return redirect('/cart/page/')

    cart_item.delete()

    return redirect('/cart/page/')


# =====================================
# FRONTEND ADD TO CART
# =====================================
def add_to_cart_page(request, product_id):

    if not request.user.is_authenticated:

        return redirect('/users/login-page/')

    try:

        product = Product.objects.get(id=product_id)

    except Product.DoesNotExist:

        return Response(
            {'error': 'Product not found'},
            status=status.HTTP_404_NOT_FOUND
        )

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item = CartItem.objects.filter(
        cart=cart,
        product=product
    ).first()

    if cart_item:

        cart_item.quantity += 1
        cart_item.save()

    else:

        CartItem.objects.create(
            cart=cart,
            product=product,
            quantity=1
        )

    return redirect('/cart/page/')


# =====================================
# ADD TO CART API
# =====================================
class AddToCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get('product_id')
        quantity = request.data.get('quantity')

        try:

            product = Product.objects.get(id=product_id)

        except Product.DoesNotExist:

            return Response(
                {'error': 'Product not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        cart, created = Cart.objects.get_or_create(
            user=request.user
        )

        cart_item = CartItem.objects.filter(
            cart=cart,
            product=product
        ).first()

        if cart_item:

            cart_item.quantity += int(quantity)
            cart_item.save()

        else:

            cart_item = CartItem.objects.create(
                cart=cart,
                product=product,
                quantity=quantity
            )

        serializer = CartItemSerializer(cart_item)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


# =====================================
# GET USER CART ITEMS
# =====================================
class CartItemListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart = Cart.objects.filter(
            user=request.user
        ).first()

        if not cart:

            return Response([])

        cart_items = CartItem.objects.filter(
            cart=cart
        )

        serializer = CartItemSerializer(
            cart_items,
            many=True
        )

        return Response(serializer.data)


# =====================================
# UPDATE CART ITEM
# =====================================
class UpdateCartItemAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def put(self, request, pk):

        try:

            cart_item = CartItem.objects.get(
                id=pk,
                cart__user=request.user
            )

        except CartItem.DoesNotExist:

            return Response(
                {'error': 'Cart item not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = CartItemSerializer(
            cart_item,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(serializer.errors)


# =====================================
# DELETE CART ITEM API
# =====================================
class DeleteCartItemAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):

        try:

            cart_item = CartItem.objects.get(
                id=pk,
                cart__user=request.user
            )

        except CartItem.DoesNotExist:

            return Response(
                {'error': 'Cart item not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        cart_item.delete()

        return Response(
            {'message': 'Deleted successfully'},
            status=status.HTTP_204_NO_CONTENT
        )


# =====================================
# INCREASE QUANTITY
# =====================================
def increase_quantity(request, pk):

    try:

        cart_item = CartItem.objects.get(
            id=pk,
            cart__user=request.user
        )

    except CartItem.DoesNotExist:

        return redirect('/cart/page/')

    cart_item.quantity += 1
    cart_item.save()

    return redirect('/cart/page/')


# =====================================
# DECREASE QUANTITY
# =====================================
def decrease_quantity(request, pk):

    try:

        cart_item = CartItem.objects.get(
            id=pk,
            cart__user=request.user
        )

    except CartItem.DoesNotExist:

        return redirect('/cart/page/')

    if cart_item.quantity > 1:

        cart_item.quantity -= 1
        cart_item.save()

    return redirect('/cart/page/')