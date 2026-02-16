from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    tags_input = forms.CharField(required=False, help_text="Comma-separated tags")
    sdgs_input = forms.CharField(required=False, help_text="Comma-separated SDGs")

    class Meta:
        model = Project
        exclude = ['owner', 'created_at', 'updated_at', 'tags', 'sdgs']
        widgets = {
            'problem_statement': forms.Textarea(attrs={'rows': 3}),
            'solution_description': forms.Textarea(attrs={'rows': 3}),
            'needs': forms.CheckboxSelectMultiple(),
            'offers': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['tags_input'].initial = ", ".join(self.instance.tags)
            self.fields['sdgs_input'].initial = ", ".join(self.instance.sdgs)

    def clean_tags_input(self):
        data = self.cleaned_data['tags_input']
        if data:
            return [tag.strip() for tag in data.split(',')]
        return []

    def clean_sdgs_input(self):
        data = self.cleaned_data['sdgs_input']
        if data:
            return [sdg.strip() for sdg in data.split(',')]
        return []

    def save(self, commit=True):
        project = super().save(commit=False)
        project.tags = self.cleaned_data['tags_input']
        project.sdgs = self.cleaned_data['sdgs_input']
        if commit:
            project.save()
            self.save_m2m()
        return project
