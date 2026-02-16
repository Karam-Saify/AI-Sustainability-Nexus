from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.DashboardOverviewView.as_view(), name='overview'),
    path('toggle-mode/', views.ToggleViewModeView.as_view(), name='toggle_mode'),
    path('team/', views.TeamListView.as_view(), name='team'),
]
