from django.contrib import admin
from .models import GarmentCategory, GarmentModel, Fabric, TailorService


# مدیریت دسته‌بندی لباس‌ها
@admin.register(GarmentCategory)
class GarmentCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)


# مدیریت مدل‌های لباس
@admin.register(GarmentModel)
class GarmentModelAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'tailor', 'is_active', 'created_at')
    list_filter = ('is_active', 'category')
    search_fields = ('name', 'tailor__user__username')


# مدیریت پارچه‌ها
@admin.register(Fabric)
class FabricAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name',)


# مدیریت خدمات پنل خیاط
@admin.register(TailorService)
class TailorServiceAdmin(admin.ModelAdmin):
    list_display = (
        'tailor',
        'garment',
        'base_price',
        'estimated_days',
        'fabric_supply_method',
        'is_active',
    )

    list_filter = ('is_active', 'fabric_supply_method', 'garment')

    search_fields = ('tailor__shop_name', 'garment__name')
