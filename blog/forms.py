from django import forms
from .models import blog  # News эмес, blog!

class blogForm(forms.ModelForm):
    class Meta:
        model = blog
        fields = ['title', 'content', 'image_url']