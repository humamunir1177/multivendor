from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, CartViewSet, OrderViewSet, RegisterViewSet, TenantViewSet
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
# from .views import product_page,add_product
from rest_framework.routers import DefaultRouter
from .views import OrderViewSet
from .views import LoginView

router = DefaultRouter()
router.register(r'orders', OrderViewSet)

urlpatterns = router.urls
router = DefaultRouter()
router.register('products', ProductViewSet)
router.register('cart', CartViewSet)
router.register('orders', OrderViewSet)
router.register('register', RegisterViewSet)
router.register('tenants', TenantViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('login/', LoginView.as_view(), name='login'),

    # path('products-page/', product_page, name='products-page'),
    # path('add-product/', add_product, name='add-product'),
]
