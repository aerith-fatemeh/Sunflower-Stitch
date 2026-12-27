from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.


class User(AbstractUser):

    ROLE_CHOICES = [
        ('customer', 'مشتری'),
        ('tailor', 'خیاط'),
    ]

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='customer'
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    def __str__(self):
        return self.username

class TailorProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='tailor_profile'
    )

    shop_name = models.CharField(max_length=100)
    address = models.TextField()
    experience = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)

    is_approved = models.BooleanField(default=False)

    def __str__(self):
        return self.shop_name

class TailorApplication(models.Model):

    STATUS_CHOICES = [
        ('pending', 'در انتظار بررسی'),
        ('approved', 'تأیید شده'),
        ('rejected', 'رد شده'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='tailor_application'
    )

    shop_name = models.CharField(max_length=100)
    address = models.TextField()
    experience = models.PositiveIntegerField(default=0)
    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username