from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.generic import TemplateView, CreateView
from django.urls import reverse_lazy
from .forms import ContactForm, NewsletterForm
from .models import NewsletterSubscription

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def careers(request):
    return render(request, 'careers.html')

def how_it_works(request):
    return render(request, 'how_it_works.html')

def blog(request):
    return render(request, 'blog.html')

def contact(request, **kwargs):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

def newsletter_subscribe(request):
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            if NewsletterSubscription.objects.filter(email=email).exists():
                messages.info(request, "You are already subscribed to our newsletter.")
            else:
                form.save()
                messages.success(request, "Thank you for subscribing to our newsletter!")
        else:
            messages.error(request, "There was an error with your subscription. Please try again.")
    
    # Redirect back to the page the user was on, or home
    next_url = request.POST.get('next', 'home')
    return redirect(next_url)
