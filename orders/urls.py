
from django.urls import path
from . import views

urlpatterns = [
    # مدیریت مدل‌های لباس
    path(
        'tailor-garments/create/',
        views.create_garment_model_view,
        name='create_garment_model'
    ),

    path(
        'tailor-garments/<int:garment_id>/edit/',
        views.edit_garment_model_view,
        name='edit_garment_model'
    ),

    path(
        'tailor-garments/<int:garment_id>/toggle/',
        views.toggle_garment_model_view,
        name='toggle_garment_model'
    ),
    
    path(
        'tailor-garments/',
        views.tailor_garments_view,
        name='tailor_garments'
    ),

    # مدیریت خدمات خیاط
    path(
        'tailor-services/create/',
        views.create_tailor_service_view,
        name='create_tailor_service'
    ),
    
    path(
        'tailor-services/',
        views.tailor_services_view,
        name='tailor_services'
    ),

    path(
        'tailor-services/<int:service_id>/edit/',
        views.edit_tailor_service_view,
        name='edit_tailor_service'
    ),

    path(
        'tailor-services/<int:service_id>/toggle/',
        views.toggle_tailor_service_view,
        name='toggle_tailor_service'
    ),
]
