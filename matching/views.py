from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Match, InvestorMatch
from projects.models import Project

@login_required
def matches_view(request):
    user = request.user
    context = {}
    
    if user.profile.role == 'OWNER':
        # Get matches for all my projects
        my_projects = Project.objects.filter(owner=user)
        project_matches = Match.objects.filter(project_a__in=my_projects).select_related('project_b')
        investor_matches = InvestorMatch.objects.filter(project__in=my_projects).select_related('investor')
        
        context['project_matches'] = project_matches
        context['investor_matches'] = investor_matches
        context['my_projects'] = my_projects
        
    elif user.profile.role == 'INVESTOR':
        # Get matches for me
        matches = InvestorMatch.objects.filter(investor=user.profile).select_related('project')
        context['matches'] = matches
        
    return render(request, 'matching/matches.html', context)
