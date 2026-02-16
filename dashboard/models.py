from django.db import models
from django.contrib.auth.models import User
import uuid

class Team(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Membership(models.Model):
    ADMIN = 'ADMIN'
    LEAD = 'LEAD'
    MEMBER = 'MEMBER'
    
    ROLE_CHOICES = [
        (ADMIN, 'Admin'),
        (LEAD, 'Team Lead'),
        (MEMBER, 'Member'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='memberships')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='members')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default=MEMBER)
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'team')

    def __str__(self):
        return f"{self.user.username} in {self.team.name} ({self.role})"

class UserPreference(models.Model):
    STANDARD = 'STANDARD'
    ANALYTICAL = 'ANALYTICAL'
    
    VIEW_MODE_CHOICES = [
        (STANDARD, 'Standard View'),
        (ANALYTICAL, 'Analytical View'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='preferences')
    last_view_mode = models.CharField(max_length=15, choices=VIEW_MODE_CHOICES, default=STANDARD)
    sidebar_collapsed = models.BooleanField(default=False)

    def __str__(self):
        return f"Preferences for {self.user.username}"

from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_preference(sender, instance, created, **kwargs):
    if created:
        UserPreference.objects.get_or_create(user=instance)

@receiver(post_save, sender=User)
def save_user_preference(sender, instance, **kwargs):
    if hasattr(instance, 'preferences'):
        instance.preferences.save()
