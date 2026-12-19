from django import forms
from .models import TimberProduct

class TimberProductForm(forms.ModelForm):
    class Meta:
        model = TimberProduct
        fields = ["name", "wood_type", "quantity", "unit_price", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Teak plank"}),
            "wood_type": forms.TextInput(attrs={"placeholder": "e.g. Teak"}),
            "quantity": forms.NumberInput(attrs={"min": "0"}),
            "unit_price": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }
