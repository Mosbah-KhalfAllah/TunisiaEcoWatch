from django.urls import path
from .views import PredictionsView, SentimentView, ScoreRisqueView, AlertesView

urlpatterns = [
    path('predictions/', PredictionsView.as_view(), name='predictions'),
    path('sentiment/', SentimentView.as_view(), name='sentiment'),
    path('score-risque/', ScoreRisqueView.as_view(), name='score-risque'),
    path('alertes/', AlertesView.as_view(), name='alertes'),
]
