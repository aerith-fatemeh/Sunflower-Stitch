from django import forms
from .models import TailorService, GarmentModel, Fabric, GarmentCategory


class TailorServiceForm(forms.ModelForm):

    base_price = forms.DecimalField(
        min_value=100000,
        label='قیمت پایه دوخت (تومان)',
        widget=forms.NumberInput(attrs={
            'min': 100000,
            'step': 1,
            'placeholder': 'مثلاً 500000'
        })
    )

    estimated_days = forms.IntegerField(
        min_value=1,
        label='زمان تقریبی دوخت (روز)',
        widget=forms.NumberInput(attrs={
            'min': 1,
            'step': 1,
            'placeholder': 'مثلاً 7'
        })
    )

    class Meta:
        model = TailorService

        fields = [
            'garment',
            'base_price',
            'estimated_days',
            'fabrics',
            'fabric_supply_method',
        ]

        labels = {
            'garment': 'مدل لباس',
            'base_price': 'قیمت پایه دوخت (تومان)',
            'estimated_days': 'زمان تقریبی دوخت (روز)',
            'fabrics': 'پارچه‌های قابل استفاده',
            'fabric_supply_method': 'روش تهیه پارچه',
        }

        widgets = {
            'garment': forms.Select(),
            'base_price': forms.NumberInput(attrs={
                'placeholder': 'مثلاً 500000'
            }),
            'estimated_days': forms.NumberInput(attrs={
                'min': 1,
                'placeholder': 'مثلاً 7'
            }),
            'fabrics': forms.CheckboxSelectMultiple(),
            'fabric_supply_method': forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['garment'].queryset = GarmentModel.objects.filter(
            is_active=True
        )

        self.fields['fabrics'].queryset = Fabric.objects.filter(
            is_active=True
        )


class GarmentModelForm(forms.ModelForm):

    class Meta:
        model = GarmentModel

        fields = [
            'category',
            'name',
            'description',
            'image',
        ]

        labels = {
            'category': 'دسته‌بندی لباس',
            'name': 'نام مدل لباس',
            'description': 'توضیحات مدل لباس',
            'image': 'تصویر لباس',
        }

        widgets = {
            'category': forms.Select(),
            'name': forms.TextInput(attrs={
                'placeholder': 'مثلاً مانتو کتی'
            }),
            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'توضیحات مربوط به مدل لباس...'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['category'].queryset = GarmentCategory.objects.filter(
            is_active=True
        )
