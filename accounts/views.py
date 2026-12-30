from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, TailorApplicationForm, UserUpdateForm
from .models import TailorApplication
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from accounts.models import TailorProfile
from orders.models import TailorService
# Create your views here.


def register_view(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('customer_dashboard')

    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })

@login_required
def tailor_application_view(request):

    if request.user.role != 'customer':
        return redirect('register')

    if TailorApplication.objects.filter(
        user=request.user
    ).exists():
        return redirect('customer_dashboard')

    if request.method == 'POST':
        form = TailorApplicationForm(request.POST)

        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()

            return redirect('customer_dashboard')

    else:
        form = TailorApplicationForm()

    return render(
        request,
        'accounts/tailor_application.html',
        {'form': form}
    )

@login_required
def application_status_view(request):
    application = TailorApplication.objects.filter(
        user=request.user
    ).first()

    return render(
        request,
        'accounts/application_status.html',
        {'application': application}
    )

@login_required
def customer_dashboard_view(request):
    if request.user.role != 'customer':
        return redirect('home')

    return render(
        request,
        'accounts/customer_dashboard.html'
    )

@login_required
def edit_profile_view(request):

    if request.method == 'POST':
        form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('customer_dashboard')

    else:
        form = UserUpdateForm(instance=request.user)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )

@login_required
def change_password_view(request):

    if request.method == 'POST':
        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect('customer_dashboard')

    else:
        form = PasswordChangeForm(request.user)

    return render(
        request,
        'accounts/change_password.html',
        {'form': form}
    )

@login_required
def tailor_dashboard_view(request):

    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    services = TailorService.objects.filter(
        tailor=tailor_profile
    )

    context = {
        'tailor': tailor_profile,
        'services_count': services.count(),
        'active_services_count': services.filter(is_active=True).count(),
        'inactive_services_count': services.filter(is_active=False).count(),
    }

    return render(
        request,
        'accounts/tailor_dashboard.html',
        context
    )