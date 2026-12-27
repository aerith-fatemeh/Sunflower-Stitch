from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, TailorProfile, TailorApplication
from django.db import transaction
# Register your models here.


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        ('اطلاعات تکمیلی', {
            'fields': ('role', 'phone'),
        }),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('اطلاعات تکمیلی', {
            'fields': ('role', 'phone'),
        }),
    )


@admin.register(TailorProfile)
class TailorProfileAdmin(admin.ModelAdmin):
    list_display = ('shop_name', 'user', 'experience', 'is_approved')

    list_display_links = [ 'shop_name','user']

    list_filter = ('is_approved',)

@admin.register(TailorApplication)
class TailorApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'shop_name',
        'experience',
        'status',
        'created_at'
    )

    list_filter = ('status',)

    readonly_fields = ('created_at',)

    actions = ['approve_applications', 'reject_applications']

    @admin.action(description='تأیید درخواست‌های انتخاب شده')
    def approve_applications(self, request, queryset):

        approved_count = 0

        for application in queryset:

            if application.status != 'pending':
                continue

            with transaction.atomic():

                user = application.user

                user.role = 'tailor'
                user.save(update_fields=['role'])

                TailorProfile.objects.update_or_create(
                    user=user,
                    defaults={
                        'shop_name': application.shop_name,
                        'address': application.address,
                        'experience': application.experience,
                        'description': application.description,
                        'is_approved': True,
                    }
                )

                application.status = 'approved'
                application.save(update_fields=['status'])

                approved_count += 1

        self.message_user(
            request,
            f'{approved_count} درخواست با موفقیت تأیید شد.'
        )

    @admin.action(description='رد درخواست‌های انتخاب شده')
    def reject_applications(self, request, queryset):

        rejected_count = queryset.filter(
            status='pending'
        ).update(status='rejected')

        self.message_user(
            request,
            f'{rejected_count} درخواست رد شد.'
        )