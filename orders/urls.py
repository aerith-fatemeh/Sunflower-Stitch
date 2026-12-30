from django.urls import path
from . import views

urlpatterns = [
    path(
        'tailor-services/create/', views.create_tailor_service_view, name='create_tailor_service'
    ),

    path(
        'tailor-services/', views.tailor_services_view, name='tailor_services'
    ),

    path(
        'tailor-services/<int:service_id>/edit/', views.edit_tailor_service_view, name='edit_tailor_service'
    ),

    path(
        'tailor-services/<int:service_id>/toggle/', views.toggle_tailor_service_view, name='toggle_tailor_service'
    ),
]