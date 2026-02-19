from .serializers import UserProfileSerializers, CategorySerializers, ProductSerializers
from rest_framework import viewsets, permissions
from .models import UserProfile, Category, Product
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import ProductFilter
from .pagination import ProductPagination
from .permissions import CheckOwner


class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]



class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializers
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['product_name']
    ordering_fields = ['price', 'created_at']
    filterset_class = ProductFilter
    pagination_class = ProductPagination
    permission_classes = [permissions.IsAuthenticatedOrReadOnly, CheckOwner]

