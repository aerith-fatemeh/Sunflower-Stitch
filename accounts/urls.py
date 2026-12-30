from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from django.contrib.auth.views import LogoutView
urlpatterns = [
    path(
        'register/', views.register_view, name='register'
    ),
    
    path(
        'tailor-application/', views.tailor_application_view, name='tailor_application'
    ),

    path(
        'login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'
    ),

    path(
        'logout/', auth_views.LogoutView.as_view(), name='logout'
    ),

    path(
        'application-status/', views.application_status_view, name='application_status'
    ),

    path(
        'customer-dashboard/', views.customer_dashboard_view, name='customer_dashboard'
    ),

    path(
        'edit-profile/', views.edit_profile_view, name='edit_profile'
    ),

    path(
        'change-password/', views.change_password_view, name='change_password'
    ),

    path(
        'tailor/dashboard/', views.tailor_dashboard_view, name='tailor_dashboard'
        ),
]