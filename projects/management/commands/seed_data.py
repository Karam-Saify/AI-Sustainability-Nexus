from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import Profile
from projects.models import Project, Resource
from matching.services import run_matching_for_all

class Command(BaseCommand):
    help = 'Seed database with test data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')
        
        # Create Resources
        resources = ['Funding', 'Mentorship', 'Tech Partner', 'Marketing', 'Legal', 'Distribution']
        resource_objs = {}
        for r in resources:
            obj, _ = Resource.objects.get_or_create(name=r)
            resource_objs[r] = obj

        # Create Admin
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'adminpass')
            self.stdout.write('Created admin user')

        # Create Owner 1
        user1, created = User.objects.get_or_create(username='solar_owner', email='solar@example.com')
        if created:
            user1.set_password('testpass123')
            user1.save()
            user1.profile.role = 'OWNER'
            user1.profile.bio = 'Passionate about solar energy'
            user1.profile.save()

        # Create Owner 2
        user2, created = User.objects.get_or_create(username='water_owner', email='water@example.com')
        if created:
            user2.set_password('testpass123')
            user2.save()
            user2.profile.role = 'OWNER'
            user2.profile.bio = 'Saving water for the future'
            user2.profile.save()

        # Create Investor
        inv, created = User.objects.get_or_create(username='green_investor', email='invest@example.com')
        if created:
            inv.set_password('testpass123')
            inv.save()
            inv.profile.role = 'INVESTOR'
            inv.profile.focus_areas = 'ENERGY, WATER'
            inv.profile.preferred_stage = 'PILOT, SCALING'
            inv.profile.ticket_min = 10000
            inv.profile.ticket_max = 500000
            inv.profile.save()

        # Create Project 1
        p1, created = Project.objects.get_or_create(
            title='Solar for Schools',
            owner=user1,
            defaults={
                'summary': 'Installing solar panels in rural schools.',
                'problem_statement': 'Schools lack reliable electricity.',
                'solution_description': 'Low-cost solar installations.',
                'category': 'ENERGY',
                'stage': 'PILOT',
                'location': 'Kenya',
                'funding_needed': 50000,
                'status': 'ACTIVE'
            }
        )
        if created:
            p1.needs.add(resource_objs['Funding'], resource_objs['Mentorship'])
            p1.offers.add(resource_objs['Marketing']) # Just for testing
            p1.save()

        # Create Project 2
        p2, created = Project.objects.get_or_create(
            title='Smart Drip Irrigation',
            owner=user2,
            defaults={
                'summary': 'AI-powered irrigation system.',
                'problem_statement': 'Water wastage in agriculture.',
                'solution_description': 'IoT sensors optimize water usage.',
                'category': 'WATER',
                'stage': 'PROTOTYPE',
                'location': 'India',
                'funding_needed': 25000,
                'status': 'ACTIVE'
            }
        )
        if created:
            p2.needs.add(resource_objs['Tech Partner'])
            p2.offers.add(resource_objs['Mentorship']) # Match!
            p2.save()

        self.stdout.write('Running matching...')
        run_matching_for_all()
        
        self.stdout.write(self.style.SUCCESS('Data seeded successfully!'))
