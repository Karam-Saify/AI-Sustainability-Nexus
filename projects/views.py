from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Project
from .forms import ProjectForm

@login_required
def owner_dashboard(request):
    projects = Project.objects.filter(owner=request.user)
    return render(request, 'projects/owner_dashboard.html', {'projects': projects})

@login_required
def investor_dashboard(request):
    projects = Project.objects.filter(status='ACTIVE')
    # Simple filtering
    category = request.GET.get('category')
    stage = request.GET.get('stage')
    if category:
        projects = projects.filter(category=category)
    if stage:
        projects = projects.filter(stage=stage)
        
    return render(request, 'projects/investor_dashboard.html', {'projects': projects})

class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('owner_dashboard')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class ProjectUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('owner_dashboard')

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

class ProjectDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('owner_dashboard')

    def test_func(self):
        project = self.get_object()
        return self.request.user == project.owner

class ProjectListView(ListView):
    model = Project
    template_name = 'projects/project_list_fixed.html'
    context_object_name = 'projects'
    queryset = Project.objects.filter(status='ACTIVE')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_category'] = self.request.GET.get('category', '')
        context['current_stage'] = self.request.GET.get('stage', '')
        context['search_query'] = self.request.GET.get('q', '')
        return context

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q')
        category = self.request.GET.get('category')
        stage = self.request.GET.get('stage')
        
        if q:
            qs = qs.filter(
                Q(title__icontains=q) | 
                Q(summary__icontains=q) |
                Q(category__icontains=q)
            )
        if category:
            qs = qs.filter(category=category)
        if stage:
            qs = qs.filter(stage=stage)
            
        return qs

class ProjectDetailView(DetailView):
    model = Project
    template_name = 'projects/project_detail.html'
