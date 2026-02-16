from django.db import models
from django.contrib.auth.models import User

class Resource(models.Model):
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('ENERGY', 'Energy'),
        ('RECYCLING', 'Recycling'),
        ('WATER', 'Water'),
        ('AGRICULTURE', 'Agriculture'),
        ('SMART_CITIES', 'Smart Cities'),
        ('CLIMATE_TECH', 'Climate Tech'),
        ('OTHER', 'Other'),
    ]

    STAGE_CHOICES = [
        ('IDEA', 'Idea'),
        ('PROTOTYPE', 'Prototype'),
        ('PILOT', 'Pilot'),
        ('SCALING', 'Scaling'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('HIDDEN', 'Hidden'),
    ]

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    summary = models.CharField(max_length=255, help_text="Short summary")
    problem_statement = models.TextField()
    solution_description = models.TextField()
    
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    stage = models.CharField(max_length=20, choices=STAGE_CHOICES)
    location = models.CharField(max_length=100)
    
    needs = models.ManyToManyField(Resource, related_name='needed_by', blank=True)
    offers = models.ManyToManyField(Resource, related_name='offered_by', blank=True)
    
    funding_needed = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    business_model = models.CharField(max_length=100, blank=True)
    traction_metrics = models.TextField(blank=True)
    
    cover_image = models.ImageField(upload_to='project_covers/', null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE')
    
    tags = models.JSONField(default=list, blank=True)
    sdgs = models.JSONField(default=list, blank=True, help_text="Sustainable Development Goals")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
