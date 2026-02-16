from django.urls import path
from . import views

urlpatterns = [
    path('inbox/', views.inbox, name='inbox'),
    path('thread/<int:pk>/', views.thread_detail, name='thread_detail'),
    path('start/<int:user_id>/', views.start_thread, name='start_thread'),
]
