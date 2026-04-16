from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.utils import timezone
from datetime import timedelta
import numpy as np

from apps.economic_data.models import TauxChange, DonneesEconomiques, TendanceRecherche, ActualiteEconomique
from .models import PredictionEconomique, AnalyseSentiment, AlerteEconomique, ScoreRisqueGlobal
from .services import AnalyseurSentiment, PredicteurSeriesTemporelles, MoteurCorrelation


class PredictionsView(APIView):
    def get(self, request):
        type_pred = request.query_params.get('type', 'taux_change')
        horizon = int(request.query_params.get('horizon', 90))

        predictions = PredictionEconomique.objects.filter(
            type_prediction=type_pred,
            date_prediction=timezone.now().date()
        )

        if not predictions.exists():
            predictions_data = self._generer_predictions(type_pred, horizon)
            return Response(predictions_data)

        return Response([{
            'date': p.date_cible.isoformat(),
            'valeur': p.valeur_predite,
            'intervalle_bas': p.intervalle_bas,
            'intervalle_haut': p.intervalle_haut,
            'confiance': p.score_confiance,
        } for p in predictions])

    def _generer_predictions(self, type_pred, horizon):
        predicteur = PredicteurSeriesTemporelles()

        if type_pred == 'taux_change':
            donnees_hist = list(
                TauxChange.objects.values('date', 'usd_tnd').order_by('date')
            )
            donnees = [{'date': d['date'], 'valeur': d['usd_tnd']} for d in donnees_hist]
        else:
            donnees_hist = list(
                DonneesEconomiques.objects.filter(indicateur=type_pred)
                .values('date', 'valeur').order_by('date')
            )
            donnees = donnees_hist

        if not donnees:
            donnees = self._donnees_demo(type_pred)

        predictions = predicteur.predire(donnees, horizon)

        # Sauvegarder
        aujourd_hui = timezone.now().date()
        for pred in predictions:
            PredictionEconomique.objects.get_or_create(
                type_prediction=type_pred,
                date_prediction=aujourd_hui,
                date_cible=pred['date'],
                defaults={
                    'valeur_predite': pred['valeur'],
                    'intervalle_bas': pred.get('intervalle_bas'),
                    'intervalle_haut': pred.get('intervalle_haut'),
                    'horizon_jours': (pred['date'] - aujourd_hui).days,
                    'confiance': 'moyen',
                    'score_confiance': 0.72,
                }
            )

        return predictions

    def _donnees_demo(self, type_pred):
        from datetime import datetime
        base = datetime.now().date()
        valeurs_base = {'taux_change': 3.12, 'inflation': 9.3, 'chomage': 16.1}
        val = valeurs_base.get(type_pred, 5.0)
        return [
            {'date': base - timedelta(days=i * 30), 'valeur': val + (i * 0.05)}
            for i in range(24, 0, -1)
        ]


class SentimentView(APIView):
    def get(self, request):
        aujourd_hui = timezone.now().date()
        sentiment = AnalyseSentiment.objects.filter(date=aujourd_hui).first()

        if not sentiment:
            sentiment_data = self._analyser_sentiment_actuel()
            return Response(sentiment_data)

        return Response({
            'date': sentiment.date.isoformat(),
            'score_global': sentiment.score_global,
            'score_news': sentiment.score_news,
            'score_tendances': sentiment.score_tendances,
            'niveau_alerte': sentiment.niveau_alerte,
            'mots_cles_negatifs': sentiment.mots_cles_negatifs,
            'mots_cles_positifs': sentiment.mots_cles_positifs,
        })

    def _analyser_sentiment_actuel(self):
        analyseur = AnalyseurSentiment()

        # Analyser les actualités
        actualites = ActualiteEconomique.objects.all()[:20]
        textes_news = [f"{a.titre} {a.description}" for a in actualites]
        score_news = analyseur.analyser_corpus(textes_news) if textes_news else -0.2

        # Analyser les tendances
        tendances = TendanceRecherche.objects.filter(
            mot_cle__icontains='crise'
        ).order_by('-date')[:7]
        score_tendances = -0.3 if tendances.exists() else 0.0

        score_global = round((score_news * 0.6 + score_tendances * 0.4), 4)

        mots_info = analyseur.detecter_mots_cles_actifs(textes_news)

        niveau = 'critique' if score_global < -0.6 else \
                 'alerte' if score_global < -0.3 else \
                 'attention' if score_global < 0 else 'normal'

        aujourd_hui = timezone.now().date()
        AnalyseSentiment.objects.get_or_create(
            date=aujourd_hui,
            defaults={
                'score_global': score_global,
                'score_news': score_news,
                'score_tendances': score_tendances,
                'niveau_alerte': niveau,
                'mots_cles_negatifs': [m[0] for m in mots_info['negatifs']],
                'mots_cles_positifs': [m[0] for m in mots_info['positifs']],
            }
        )

        return {
            'date': aujourd_hui.isoformat(),
            'score_global': score_global,
            'score_news': score_news,
            'score_tendances': score_tendances,
            'niveau_alerte': niveau,
            'mots_cles_negatifs': [m[0] for m in mots_info['negatifs']],
            'mots_cles_positifs': [m[0] for m in mots_info['positifs']],
        }


class ScoreRisqueView(APIView):
    def get(self, request):
        aujourd_hui = timezone.now().date()
        score = ScoreRisqueGlobal.objects.filter(date=aujourd_hui).first()

        if not score:
            return Response(self._calculer_score_risque())

        return Response({
            'date': score.date.isoformat(),
            'score_risque': score.score_risque,
            'niveau': score.niveau,
            'composantes': {
                'change': score.composante_change,
                'inflation': score.composante_inflation,
                'sentiment': score.composante_sentiment,
                'tendances': score.composante_tendances,
            },
            'recommandations': MoteurCorrelation().generer_recommandations(
                score.score_risque, score.niveau
            ),
        })

    def _calculer_score_risque(self):
        moteur = MoteurCorrelation()

        taux_recents = list(
            TauxChange.objects.order_by('-date').values_list('usd_tnd', flat=True)[:30]
        )
        inflation_recente = list(
            DonneesEconomiques.objects.filter(indicateur='inflation')
            .order_by('-date').values_list('valeur', flat=True)[:5]
        )
        tendances_crise = list(
            TendanceRecherche.objects.filter(mot_cle__icontains='crise')
            .order_by('-date').values_list('score_tendance', flat=True)[:14]
        )

        donnees = {
            'taux_change': list(reversed(taux_recents)) if taux_recents else [3.10, 3.12, 3.15],
            'inflation': list(reversed(inflation_recente)) if inflation_recente else [9.3],
            'sentiment': -0.25,
            'tendances_crise': list(reversed(tendances_crise)) if tendances_crise else [45, 50, 55],
        }

        resultat = moteur.calculer_score_risque(donnees)
        alertes = moteur.detecter_correlations(donnees)
        recommandations = moteur.generer_recommandations(
            resultat['score_global'], resultat['niveau']
        )

        aujourd_hui = timezone.now().date()
        comp = resultat['composantes']
        ScoreRisqueGlobal.objects.get_or_create(
            date=aujourd_hui,
            defaults={
                'score_risque': resultat['score_global'],
                'composante_change': comp.get('change', 0),
                'composante_inflation': comp.get('inflation', 0),
                'composante_sentiment': comp.get('sentiment', 0),
                'composante_tendances': comp.get('tendances', 0),
                'niveau': resultat['niveau'],
            }
        )

        return {
            'date': aujourd_hui.isoformat(),
            'score_risque': resultat['score_global'],
            'niveau': resultat['niveau'],
            'composantes': comp,
            'alertes_correlations': alertes,
            'recommandations': recommandations,
        }


class AlertesView(APIView):
    def get(self, request):
        alertes = AlerteEconomique.objects.filter(est_active=True)[:10]
        return Response([{
            'id': a.id,
            'titre': a.titre,
            'description': a.description,
            'niveau': a.niveau,
            'indicateur': a.indicateur_concerne,
            'recommandation': a.recommandation,
            'date': a.created_at.isoformat(),
        } for a in alertes])
