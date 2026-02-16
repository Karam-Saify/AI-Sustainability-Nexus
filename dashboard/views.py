from django.shortcuts import render, redirect
from django.views.generic import TemplateView, View
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import UserPreference, Membership, Team

class DashboardOverviewView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/overview.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ensure preference exists
        pref, created = UserPreference.objects.get_or_create(user=self.request.user)
        
        # Determine view mode from preference
        view_mode = pref.last_view_mode
        
        # Add basic stats for the dashboard
        context['view_mode'] = view_mode
        context['teams'] = Team.objects.filter(members__user=self.request.user)
        
        return context

class ToggleViewModeView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        pref, created = UserPreference.objects.get_or_create(user=request.user)
        new_mode = request.POST.get('mode')
        
        if new_mode in [UserPreference.STANDARD, UserPreference.ANALYTICAL]:
            pref.last_view_mode = new_mode
            pref.save()
            
        return redirect(request.META.get('HTTP_REFERER', 'dashboard:overview'))

class TeamListView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/team.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        pref, _ = UserPreference.objects.get_or_create(user=self.request.user)
        context['view_mode'] = pref.last_view_mode
        context['memberships'] = Membership.objects.filter(user=self.request.user).select_related('team')
        return context
