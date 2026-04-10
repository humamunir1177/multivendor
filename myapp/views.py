from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.contrib.auth import authenticate
from django.shortcuts import render, redirect

from .models import Product, Cart, Order, Tenant, User
from .serializers import (
    ProductSerializer, CartSerializer, OrderSerializer,
    TenantSerializer, RegisterSerializer
)

# Product Endpoint
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]

# Cart Endpoint
class CartViewSet(viewsets.ModelViewSet):
    queryset = Cart.objects.all()
    serializer_class = CartSerializer

# Order Endpoint
class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

# Registration Endpoint
class RegisterViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

# Tenant Endpoint (protected)
class TenantViewSet(viewsets.ModelViewSet):
    queryset = Tenant.objects.all()
    serializer_class = TenantSerializer
    permission_classes = [IsAuthenticated]

# ✅ Login Endpoint
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(username=username, password=password)

        if user:
            return Response({
                "message": "Login successful",
                "username": user.username
            })
        return Response({
            "error": "Invalid credentials"
        }, status=400)

# Optional: Home pages / frontend endpoints
# def home(request):
#     return render(request, 'index.html')
#
# def product_page(request):
#     products = Product.objects.all()
#     return render(request, "products.html", {"products": products})
#
# def add_product(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         price = request.POST.get("price")
#         Product.objects.create(name=name, price=price)
#         return redirect("products-page")
#     return render(request, "add_product.html")