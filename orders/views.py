from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from accounts.models import TailorProfile
from .forms import TailorServiceForm, GarmentModelForm
from .models import TailorService, GarmentModel
# Create your views here.


@login_required
def create_garment_model_view(request):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    if request.method == 'POST':
        form = GarmentModelForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            garment = form.save(commit=False)
            garment.tailor = tailor_profile
            garment.save()

            return redirect('tailor_garments')

    else:
        form = GarmentModelForm()

    return render(
        request,
        'orders/create_garment_model.html',
        {'form': form}
    )

@login_required
def edit_garment_model_view(request, garment_id):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    garment = get_object_or_404(
        GarmentModel,
        id=garment_id,
        tailor=tailor_profile
    )

    if request.method == 'POST':
        form = GarmentModelForm(
            request.POST,
            request.FILES,
            instance=garment
        )

        if form.is_valid():
            form.save()
            return redirect('tailor_garments')

    else:
        form = GarmentModelForm(instance=garment)

    return render(
        request,
        'orders/edit_garment_model.html',
        {
            'form': form,
            'garment': garment
        }
    )

@login_required
def toggle_garment_model_view(request, garment_id):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    if request.method != 'POST':
        return redirect('tailor_garments')

    garment = get_object_or_404(
        GarmentModel,
        id=garment_id,
        tailor=tailor_profile
    )

    garment.is_active = not garment.is_active
    garment.save(update_fields=['is_active'])

    return redirect('tailor_garments')

@login_required
def tailor_garments_view(request):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    garments = GarmentModel.objects.filter(
        tailor=tailor_profile
    ).select_related('category').order_by('-created_at')

    return render(
        request,
        'orders/tailor_garments.html',
        {'garments': garments}
    )


@login_required
def create_tailor_service_view(request):

    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    if request.method == 'POST':
        form = TailorServiceForm(request.POST)

        if form.is_valid():
            garment = form.cleaned_data['garment']

            already_exists = TailorService.objects.filter(
                tailor=tailor_profile,
                garment=garment
            ).exists()

            if already_exists:
                form.add_error(
                    'garment',
                    'شما قبلاً برای این مدل لباس یک خدمت ثبت کرده‌اید.'
                )
            else:
                service = form.save(commit=False)
                service.tailor = tailor_profile
                service.save()
                form.save_m2m()

                return redirect('tailor_services')

    else:
        form = TailorServiceForm()

    return render(
        request,
        'orders/create_tailor_service.html',
        {'form': form}
    )

@login_required
def tailor_services_view(request):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    services = TailorService.objects.filter(
        tailor=tailor_profile
    ).select_related('garment').prefetch_related('fabrics')

    return render(
        request,
        'orders/tailor_services.html',
        {'services': services}
    )

@login_required
def edit_tailor_service_view(request, service_id):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    service = get_object_or_404(
        TailorService,
        id=service_id,
        tailor=tailor_profile
    )

    if request.method == 'POST':
        form = TailorServiceForm(request.POST, instance=service)

        if form.is_valid():
            form.save()
            return redirect('tailor_services')

    else:
        form = TailorServiceForm(instance=service)

    return render(
        request,
        'orders/edit_tailor_service.html',
        {
            'form': form,
            'service': service
        }
    )

@login_required
def toggle_tailor_service_view(request, service_id):
    if request.user.role != 'tailor':
        return redirect('login')

    try:
        tailor_profile = request.user.tailor_profile
    except TailorProfile.DoesNotExist:
        return redirect('login')

    if request.method != 'POST':
        return redirect('tailor_services')

    service = get_object_or_404(
        TailorService,
        id=service_id,
        tailor=tailor_profile
    )

    service.is_active = not service.is_active
    service.save(update_fields=['is_active'])

    return redirect('tailor_services')