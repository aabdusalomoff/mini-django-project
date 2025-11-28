from django.contrib import admin
from .models import Category, House


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name']


@admin.register(House)
class HouseAdmin(admin.ModelAdmin):
    list_display = ['title', 'price', 'category']
    list_filter = ['category']
    search_fields = ['title', 'desc']

