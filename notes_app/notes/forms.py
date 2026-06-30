from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['note_text']
        widgets = {
            'note_text': forms.Textarea(attrs={
                'placeholder': 'Write your note here…',
                'rows': 6,
            })
        }
