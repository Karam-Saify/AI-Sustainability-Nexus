from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/owner/', views.owner_dashboard, name='owner_dashboard'),
    path('dashboard/investor/', views.investor_dashboard, name='investor_dashboard'),
    path('create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('<int:pk>/edit/', views.ProjectUpdateView.as_view(), name='project_edit'),
    path('<int:pk>/delete/', views.ProjectDeleteView.as_view(), name='project_delete'),
    path('', views.ProjectListView.as_view(), name='project_list'),
    path('browse/', views.ProjectListView.as_view(), name='project_browse'),
    path('<int:pk>/', views.ProjectDetailView.as_view(), name='project_detail'),
]
