from django import forms

from .models import MealLog


class MealLogForm(forms.ModelForm):
    is_healthy = forms.TypedChoiceField(
        label='Какой это приём пищи?',
        choices=((True, 'Healthy power-up'), (False, 'Unhealthy slip')),
        coerce=lambda value: value == 'True' or value is True,
        widget=forms.RadioSelect,
        initial=True,
    )

    class Meta:
        model = MealLog
        fields = ['is_healthy', 'description']
        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 2,
                'placeholder': 'Опиши блюдо или эмоции (по желанию).',
                'class': 'input',
            })
        }
        labels = {
            'description': 'Комментарий',
        }
