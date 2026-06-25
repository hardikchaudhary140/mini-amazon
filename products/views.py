from django.shortcuts import render
from django.core.paginator import Paginator

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .pagination import ProductPagination
from .models import Product
from .serializers import ProductSerializer


# =========================
# FRONTEND PRODUCT PAGE
# SEARCH + FILTER + PAGINATION
# =========================
def product_page(request):

    products = Product.objects.all()

    # Search
    search = request.GET.get('search')

    if search:
        products = products.filter(
            name__icontains=search
        )

    # Min Price
    min_price = request.GET.get('min_price')

    if min_price:
        products = products.filter(
            price__gte=min_price
        )

    # Max Price
    max_price = request.GET.get('max_price')

    if max_price:
        products = products.filter(
            price__lte=max_price
        )

    # Pagination
    paginator = Paginator(products, 5)

    page_number = request.GET.get('page')

    products = paginator.get_page(page_number)

    context = {
        'products': products
    }

    return render(
        request,
        'products/product_list.html',
        context
    )


# =========================
# GET all products
# POST new product
# SEARCH + FILTER + PAGINATION
# =========================
class ProductListCreateAPIView(APIView):

    def get(self, request):

        products = Product.objects.all()

        # Search
        search = request.query_params.get('search')

        if search:
            products = products.filter(
                name__icontains=search
            )

        # Min Price
        min_price = request.query_params.get('min_price')

        if min_price:
            products = products.filter(
                price__gte=min_price
            )

        # Max Price
        max_price = request.query_params.get('max_price')

        if max_price:
            products = products.filter(
                price__lte=max_price
            )

        paginator = ProductPagination()

        paginated_products = paginator.paginate_queryset(
            products,
            request
        )

        serializer = ProductSerializer(
            paginated_products,
            many=True
        )

        return paginator.get_paginated_response(
            serializer.data
        )

    def post(self, request):

        serializer = ProductSerializer(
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


# =========================
# GET single product
# PUT update
# PATCH partial update
# DELETE product
# =========================
class ProductDetailAPIView(APIView):

    def get_product(self, pk):

        try:
            return Product.objects.get(
                id=pk
            )

        except Product.DoesNotExist:
            return None

    def get(self, request, pk):

        product = self.get_product(pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(product)

        return Response(serializer.data)

    def put(self, request, pk):

        product = self.get_product(pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(
            product,
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def patch(self, request, pk):

        product = self.get_product(pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(
            product,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):

        product = self.get_product(pk)

        if not product:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        product.delete()

        return Response(
            {"message": "Deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )