from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Count
from .models import Thread, Message

@login_required
def inbox(request):
    threads = request.user.threads.annotate(
        last_message_time=Count('messages')
    ).order_by('-updated_at')
    return render(request, 'messaging/inbox.html', {'threads': threads})

@login_required
def thread_detail(request, pk):
    thread = get_object_or_404(Thread, pk=pk)
    if request.user not in thread.participants.all():
        return redirect('inbox')
        
    if request.method == 'POST':
        body = request.POST.get('body')
        if body:
            Message.objects.create(thread=thread, sender=request.user, body=body)
            thread.save() # Update updated_at
            return redirect('thread_detail', pk=pk)
            
    return render(request, 'messaging/thread_detail.html', {'thread': thread})

@login_required
def start_thread(request, user_id):
    other_user = get_object_or_404(User, pk=user_id)
    if other_user == request.user:
        return redirect('inbox')
        
    # Check if thread already exists
    # This is a bit complex with ManyToMany, simplified for MVP:
    # Find threads where both are participants and count is 2
    threads = Thread.objects.filter(participants=request.user).filter(participants=other_user)
    if threads.exists():
        return redirect('thread_detail', pk=threads.first().pk)
        
    # Create new thread
    thread = Thread.objects.create()
    thread.participants.add(request.user, other_user)
    return redirect('thread_detail', pk=thread.pk)
