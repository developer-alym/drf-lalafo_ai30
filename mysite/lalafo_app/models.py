from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MaxValueValidator, MinValueValidator


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(16),
                                                                  MaxValueValidator(65)])
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    created_at = models.DateField(auto_now_add=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.username

class Category(models.Model):
    category_name = models.CharField(max_length=32, unique=True)
    category_image = models.ImageField(upload_to='category_images/')

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    product_image = models.ImageField()
    phone_number = PhoneNumberField(region='KG', default='+996')
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField()
    price = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

    def __str__(self):
        return f'{self.category}: {self.product_name}'


