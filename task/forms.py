from django import forms
from django.forms import ModelForm

from .models import Task

class TaskForm(forms.ModelForm):
    tache = forms.CharField(max_length=150, widget=forms.TextInput(attrs={
        'placeholder': 'Entrez votre tâche',
        'class': 'form-control form-control-lg',
    }))
    
    class Meta:
        model = Task
        fields = [
            'tache',
        ]
