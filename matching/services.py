from projects.models import Project
from accounts.models import Profile
from .models import Match, InvestorMatch

def compute_project_matches(project):
    """
    Compute matches between the given project and all other active projects.
    """
    candidates = Project.objects.filter(status='ACTIVE').exclude(pk=project.pk)
    
    for candidate in candidates:
        score = 0
        reasons = []
        
        # 1. Needs <-> Offers (Highest Priority)
        # My needs match their offers
        my_needs = set(project.needs.all())
        their_offers = set(candidate.offers.all())
        overlap_needs = my_needs.intersection(their_offers)
        if overlap_needs:
            points = len(overlap_needs) * 10
            score += min(points, 40) # Max 40
            reasons.append(f"They offer what you need: {', '.join([r.name for r in overlap_needs])}")
            
        # My offers match their needs
        my_offers = set(project.offers.all())
        their_needs = set(candidate.needs.all())
        overlap_offers = my_offers.intersection(their_needs)
        if overlap_offers:
            points = len(overlap_offers) * 10
            score += min(points, 20) # Max 20
            reasons.append(f"You offer what they need: {', '.join([r.name for r in overlap_offers])}")
            
        # 2. Domain Fit (Category)
        if project.category == candidate.category:
            score += 25
            reasons.append(f"Same category: {project.get_category_display()}")
            
        # 3. Stage Compatibility
        # Simple logic: adjacent stages are compatible? Or same stage?
        # User said "compatible stage (+5)". Let's assume same stage for now or define compatibility map.
        if project.stage == candidate.stage:
            score += 5
            reasons.append("Same stage")
            
        # 4. Geography
        if project.location.lower() == candidate.location.lower():
            score += 10
            reasons.append(f"Same location: {project.location}")
            
        # Save Match if score > 0
        if score > 0:
            Match.objects.update_or_create(
                project_a=project,
                project_b=candidate,
                defaults={'score': score, 'reasons': reasons}
            )

def compute_investor_matches(project):
    """
    Compute matches between the given project and all investors.
    """
    investors = Profile.objects.filter(role='INVESTOR')
    
    for investor in investors:
        score = 0
        reasons = []
        
        # 1. Thesis Fit (Category)
        if investor.focus_areas:
            focus_areas = [f.strip() for f in investor.focus_areas.split(',')]
            if project.category in focus_areas or project.get_category_display() in focus_areas:
                score += 30
                reasons.append(f"Matches investor focus: {project.get_category_display()}")
        
        # 2. Stage Fit
        if investor.preferred_stage:
            preferred_stages = [s.strip() for s in investor.preferred_stage.split(',')]
            if project.stage in preferred_stages or project.get_stage_display() in preferred_stages:
                score += 20
                reasons.append(f"Matches investor stage preference: {project.get_stage_display()}")
                
        # 3. Ticket Size Fit
        if project.funding_needed:
            if investor.ticket_min and project.funding_needed >= investor.ticket_min:
                if investor.ticket_max and project.funding_needed <= investor.ticket_max:
                    score += 20
                    reasons.append("Funding amount within investor ticket range")
                elif not investor.ticket_max:
                    score += 20
                    reasons.append("Funding amount above investor min ticket")
            elif investor.ticket_max and project.funding_needed <= investor.ticket_max:
                 # If no min specified but fits max
                 score += 20
                 reasons.append("Funding amount within investor max ticket")

        # 4. Geography
        if investor.regions:
            regions = [r.strip().lower() for r in investor.regions.split(',')]
            if project.location.lower() in regions:
                score += 10
                reasons.append(f"Location match: {project.location}")
                
        # Save Match if score > 0
        if score > 0:
            InvestorMatch.objects.update_or_create(
                investor=investor,
                project=project,
                defaults={'score': score, 'reasons': reasons}
            )

def run_matching_for_all():
    projects = Project.objects.filter(status='ACTIVE')
    for project in projects:
        compute_project_matches(project)
        compute_investor_matches(project)
