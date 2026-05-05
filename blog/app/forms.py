from django import forms
from .models import Post

class Modelform(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['textarea','img']
        labels = {
            'textarea': 'Description',
            'img': 'Add Image'
        }
        widgets = {
            'textarea': forms.Textarea(attrs={'class': 'form-control bg-white', 'placeholder': 'Enter description...'}),
            'img': forms.ClearableFileInput(attrs={'class': 'form-control bg-white'}),
        }
