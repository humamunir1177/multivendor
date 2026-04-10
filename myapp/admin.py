from django.contrib import admin
from .models import User, Shop, Product, Cart, CartItem, Order, OrderItem, Review, Commission

admin.site.register(User)
admin.site.register(Shop)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(CartItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Review)
admin.site.register(Commission)