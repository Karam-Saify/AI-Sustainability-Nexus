from django.test import TestCase, Client
from django.urls import reverse
from .models import ContactMessage, NewsletterSubscription

class CoreAppTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_urls_resolve(self):
        """Verify all core URLs resolve correctly"""
        url_names = ['home', 'about', 'careers', 'how_it_works', 'contact', 'blog']
        for name in url_names:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 200)

    def test_contact_form_submission(self):
        """Verify contact form saves to DB"""
        url = reverse('contact')
        data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'subject': 'Test Subject',
            'message': 'Test Message'
        }
        response = self.client.post(url, data)
        self.assertEqual(response.status_code, 302) # Redirect on success
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.first().subject, 'Test Subject')

    def test_newsletter_subscription(self):
        """Verify newsletter subscription and duplicate handling"""
        url = reverse('newsletter_subscribe')
        email = 'sub@example.com'
        
        # Initial subscription
        response = self.client.post(url, {'email': email})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(NewsletterSubscription.objects.count(), 1)

        # Duplicate subscription
        response = self.client.post(url, {'email': email})
        self.assertEqual(response.status_code, 302)
        self.assertEqual(NewsletterSubscription.objects.count(), 1) # Still 1
