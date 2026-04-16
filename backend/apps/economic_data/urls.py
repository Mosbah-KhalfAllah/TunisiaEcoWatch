from django.urls import path
from .views import TauxChangeView, IndicateursEconomiquesView, ActualitesView, TendancesView, collecter_toutes_donnees

urlpatterns = [
    path('taux-change/', TauxChangeView.as_view(), name='taux-change'),
    path('indicateurs/', IndicateursEconomiquesView.as_view(), name='indicateurs'),
    path('actualites/', ActualitesView.as_view(), name='actualites'),
    path('tendances/', TendancesView.as_view(), name='tendances'),
    path('collecter/', collecter_toutes_donnees, name='collecter'),
]
