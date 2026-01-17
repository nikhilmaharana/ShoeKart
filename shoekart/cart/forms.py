from django import forms

class CartAddProductForm(forms.Form):
    quantity = forms.TypedChoiceField(
        choices=[(i, str(i)) for i in range(1, 21)],
        coerce=int,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    size = forms.CharField(
        max_length=10,
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    override = forms.BooleanField(
        required=False,
        initial=False,
        widget=forms.HiddenInput
    )
    
    def __init__(self, *args, **kwargs):
        available_sizes = kwargs.pop('available_sizes', [])
        super().__init__(*args, **kwargs)
        
        if available_sizes:
            self.fields['size'].required = True
            self.fields['size'].widget = forms.Select(
                choices=[('', 'Select Size')] + [(size, size) for size in available_sizes],
                attrs={'class': 'form-select'}
            )
