from django.urls import path
from .views import DashboardPrincipalView, StatistiquesView

urlpatterns = [
    path('', DashboardPrincipalView.as_view(), name='dashboard'),
    path('stats/', StatistiquesView.as_view(), name='statistiques'),
]
