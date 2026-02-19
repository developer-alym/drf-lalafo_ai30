from rest_framework import serializers
from .models import UserProfile, Category, Product


class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'profile_image']

class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name', 'category_image']


class ProductSerializers(serializers.ModelSerializer):
    category = CategorySerializers()
    owner = UserProfileSerializers()

    class Meta:
        model = Product
        fields = ['id', 'category', 'product_name', 'product_image',
                  'phone_number', 'price', 'description', 'created_at',
                  'updated_at', 'owner']


