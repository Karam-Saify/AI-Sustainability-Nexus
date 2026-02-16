from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile
from projects.models import Project

class SignupForm(UserCreationForm):
    role = forms.ChoiceField(choices=Profile.ROLE_CHOICES)
    location = forms.CharField(max_length=100, required=False, help_text="Your personal location")
    organization = forms.CharField(max_length=100, required=False)
    bio = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)
    
    # Project Initial Fields (Conditional for Owners)
    project_title = forms.CharField(max_length=200, required=False, label="Project Title")
    project_category = forms.ChoiceField(choices=Project.CATEGORY_CHOICES, required=False, label="Project Category")
    project_summary = forms.CharField(max_length=255, required=False, label="Short Project Summary", widget=forms.TextInput(attrs={'placeholder': 'One powerful sentence about your mission'}))
    project_location = forms.CharField(max_length=100, required=False, label="Project Location")

    class Meta:
        model = User
        fields = ['username', 'email']

    def save(self, commit=True):
        user = super().save(commit=False)
        if commit:
            user.save()
            # Profile is created by signal, update it
            profile = user.profile
            profile.role = self.cleaned_data['role']
            profile.location = self.cleaned_data['location']
            profile.organization = self.cleaned_data['organization']
            profile.bio = self.cleaned_data['bio']
            profile.save()

            # Create initial project if owner
            if profile.role == 'OWNER' and self.cleaned_data.get('project_title'):
                Project.objects.create(
                    owner=user,
                    title=self.cleaned_data['project_title'],
                    category=self.cleaned_data['project_category'],
                    summary=self.cleaned_data['project_summary'] or "A new sustainability project.",
                    location=self.cleaned_data['project_location'] or profile.location or "Global",
                    status='HIDDEN', # Start as draft
                    stage='IDEA',
                    problem_statement="To be defined.",
                    solution_description="To be defined."
                )
        return user

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        exclude = ['user']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 4}),
            'focus_areas': forms.TextInput(attrs={'placeholder': 'e.g. Energy, Solar, Waste'}),
            'regions': forms.TextInput(attrs={'placeholder': 'e.g. East Africa, Global'}),
        }
