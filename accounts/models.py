from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class Profile(models.Model):
    ROLE_CHOICES = [
        ('OWNER', 'Project Owner'),
        ('INVESTOR', 'Investor'),
        ('ADMIN', 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='OWNER')
    location = models.CharField(max_length=100, blank=True)
    organization = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    
    # Investor specific fields
    focus_areas = models.TextField(blank=True, help_text="Comma-separated categories")
    preferred_stage = models.CharField(max_length=100, blank=True)
    ticket_min = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    ticket_max = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    regions = models.TextField(blank=True, help_text="Comma-separated regions")

    def __str__(self):
        return f"{self.user.username} - {self.role}"

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()
