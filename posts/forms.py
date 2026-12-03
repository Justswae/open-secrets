
from django import forms
from .models import Post, Comment


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = ['content', 'image']

        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 8,
                'placeholder': "What's on your mind?",
                'class': 'post-textarea',
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'post-image-input',
            }),
        }


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ['content']

        widgets = {
            'content': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Write a comment...',
            }),
        }
