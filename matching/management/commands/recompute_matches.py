from django.core.management.base import BaseCommand
from matching.services import run_matching_for_all

class Command(BaseCommand):
    help = 'Recompute matches for all active projects'

    def handle(self, *args, **options):
        self.stdout.write('Starting matching process...')
        run_matching_for_all()
        self.stdout.write(self.style.SUCCESS('Successfully recomputed matches'))
