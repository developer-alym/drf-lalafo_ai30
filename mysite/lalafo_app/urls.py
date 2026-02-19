from django.urls import path, include
from rest_framework import routers
from .views import ProductViewSet, UserProfileViewSet, CategoryViewSet


router = routers.DefaultRouter()
router.register(r'user_profile', UserProfileViewSet, basename='user-profile')
router.register(r'product', ProductViewSet, basename='product')
router.register(r'category', CategoryViewSet, basename='category')


urlpatterns = [
    path('', include(router.urls))
]
