from django.db import models
from accounts.models import TailorProfile
from django.conf import settings
from django.core.validators import MinValueValidator
# Create your models here.

class GarmentCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class GarmentModel(models.Model):

    tailor = models.ForeignKey(
    TailorProfile,
    on_delete=models.CASCADE,
    related_name='garments',
    )

    category = models.ForeignKey(
    GarmentCategory,
    on_delete=models.PROTECT,
    related_name='garments',
    )

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    image = models.ImageField(
        upload_to='garments/',
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Fabric(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class TailorService(models.Model):

    FABRIC_SUPPLY_CHOICES = [
        ('tailor', 'تهیه توسط خیاط'),
        ('customer', 'تهیه توسط مشتری'),
        ('both', 'انتخابی (مشتری یا خیاط)'),
    ]

    tailor = models.ForeignKey(
        TailorProfile,
        on_delete=models.CASCADE,
        related_name='services'
    )

    garment = models.ForeignKey(
        GarmentModel,
        on_delete=models.CASCADE,
        related_name='tailor_services'
    )

    base_price = models.DecimalField(
    max_digits=12,
    decimal_places=0,
    validators=[MinValueValidator(100000)]
)

    estimated_days = models.PositiveIntegerField(
    validators=[MinValueValidator(1)]
)

    fabrics = models.ManyToManyField(
        Fabric,
        related_name='tailor_services',
        blank=True
    )

    fabric_supply_method = models.CharField(
        max_length=10,
        choices=FABRIC_SUPPLY_CHOICES
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('tailor', 'garment')

    def __str__(self):
        return f'{self.tailor.shop_name} - {self.garment.name}'


class OrderRequest(models.Model):

    STATUS_CHOICES = [
        ('pending', 'در انتظار پاسخ خیاط'),
        ('accepted', 'پذیرفته شده'),
        ('rejected', 'رد شده'),
        ('in_progress', 'در حال دوخت'),
        ('completed', 'تکمیل شده'),
        ('cancelled', 'لغو شده'),
    ]

    FABRIC_SUPPLY_CHOICES = [
        ('tailor', 'تهیه توسط خیاط'),
        ('customer', 'تهیه توسط مشتری'),
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='order_requests'
    )

    tailor_service = models.ForeignKey(
        TailorService,
        on_delete=models.PROTECT,
        related_name='order_requests'
    )

    fabric = models.ForeignKey(
        Fabric,
        on_delete=models.PROTECT,
        related_name='order_requests'
    )

    fabric_supply = models.CharField(
        max_length=10,
        choices=FABRIC_SUPPLY_CHOICES
    )

    status = models.CharField(
        max_length=15,
        choices=STATUS_CHOICES,
        default='pending'
    )

    measurements = models.JSONField(
        default=dict,
        blank=True
    )

    customer_description = models.TextField(
        blank=True
    )

    price_at_request = models.DecimalField(
        max_digits=12,
        decimal_places=0,
        null=True,
        blank=True
    )

    estimated_days_at_request = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f'{self.customer.username} - {self.tailor_service.garment.name}'