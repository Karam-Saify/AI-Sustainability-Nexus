from django.db import models
from projects.models import Project
from accounts.models import Profile

class Match(models.Model):
    project_a = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='matches_as_a')
    project_b = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='matches_as_b')
    score = models.IntegerField(default=0)
    reasons = models.JSONField(default=list, help_text="List of reasons for the match")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('project_a', 'project_b')
        ordering = ['-score']

    def __str__(self):
        return f"{self.project_a} <-> {self.project_b} ({self.score})"

class InvestorMatch(models.Model):
    investor = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='project_matches')
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='investor_matches')
    score = models.IntegerField(default=0)
    reasons = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('investor', 'project')
        ordering = ['-score']

    def __str__(self):
        return f"{self.investor} -> {self.project} ({self.score})"
