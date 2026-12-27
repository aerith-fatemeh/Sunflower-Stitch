from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import RegisterForm, TailorApplicationForm, UserUpdateForm
from .models import TailorApplication
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash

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