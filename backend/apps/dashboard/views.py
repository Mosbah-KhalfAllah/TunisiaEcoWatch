from rest_framework.views import APIView
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta

from apps.economic_data.models import TauxChange, DonneesEconomiques, ActualiteEconomique, TendanceRecherche
from apps.ai_engine.models import ScoreRisqueGlobal, PredictionEconomique, AnalyseSentiment


class DashboardPrincipalView(APIView):
    """Endpoint principal — toutes les données pour le dashboard en un seul appel"""

    def get(self, request):
        aujourd_hui = timezone.now().date()
        hier = aujourd_hui - timedelta(days=1)

        # Taux de change actuel
        taux_actuel = TauxChange.objects.order_by('-date').first()
        taux_hier = TauxChange.objects.filter(date=hier).first()

        taux_data = {
            'valeur': taux_actuel.usd_tnd if taux_actuel else 3.12,
            'variation': round(
                ((taux_actuel.usd_tnd - taux_hier.usd_tnd) / taux_hier.usd_tnd * 100)
                if taux_actuel and taux_hier else 0.15, 2
            ),
            'date': taux_actuel.date.isoformat() if taux_actuel else aujourd_hui.isoformat(),
        }

        # Score de risque
        score = ScoreRisqueGlobal.objects.filter(date=aujourd_hui).first()
        score_data = {
            'score': score.score_risque if score else 62.0,
            'niveau': score.niveau if score else 'alerte',
        }

        # Prédictions
        predictions_change = list(
            PredictionEconomique.objects.filter(
                type_prediction='taux_change',
                date_prediction=aujourd_hui,
            ).values('date_cible', 'valeur_predite', 'intervalle_bas', 'intervalle_haut')[:12]
        )

        # Sentiment
        sentiment = AnalyseSentiment.objects.filter(date=aujourd_hui).first()
        sentiment_data = {
            'score': sentiment.score_global if sentiment else -0.25,
            'niveau': sentiment.niveau_alerte if sentiment else 'attention',
            'mots_negatifs': sentiment.mots_cles_negatifs if sentiment else ['inflation', 'crise'],
        }

        # Historique taux 30 jours
        historique_taux = list(
            TauxChange.objects.order_by('-date').values('date', 'usd_tnd')[:30]
        )

        # Indicateurs clés
        inflation = DonneesEconomiques.objects.filter(indicateur='inflation').order_by('-date').first()
        chomage = DonneesEconomiques.objects.filter(indicateur='chomage').order_by('-date').first()

        # Actualités récentes
        actualites = list(
            ActualiteEconomique.objects.order_by('-date_publication').values(
                'titre', 'source', 'sentiment', 'date_publication'
            )[:5]
        )

        # Tendances recherche
        tendances = {}
        for t in TendanceRecherche.objects.order_by('-date')[:50]:
            if t.mot_cle not in tendances:
                tendances[t.mot_cle] = t.score_tendance

        return Response({
            'taux_change': taux_data,
            'score_risque': score_data,
            'predictions_taux': [
                {
                    'date': str(p['date_cible']),
                    'valeur': p['valeur_predite'],
                    'bas': p['intervalle_bas'],
                    'haut': p['intervalle_haut'],
                }
                for p in predictions_change
            ],
            'sentiment': sentiment_data,
            'historique_taux': [
                {'date': str(h['date']), 'valeur': h['usd_tnd']}
                for h in reversed(historique_taux)
            ],
            'indicateurs': {
                'inflation': inflation.valeur if inflation else 9.3,
                'chomage': chomage.valeur if chomage else 16.1,
                'taux_directeur_bct': 8.0,
            },
            'actualites': [
                {
                    'titre': a['titre'],
                    'source': a['source'],
                    'sentiment': a['sentiment'],
                    'date': str(a['date_publication']),
                }
                for a in actualites
            ],
            'tendances_recherche': tendances,
            'derniere_mise_a_jour': timezone.now().isoformat(),
        })


class StatistiquesView(APIView):
    """Statistiques pour les graphiques"""

    def get(self, request):
        type_stat = request.query_params.get('type', 'taux_change')
        jours = int(request.query_params.get('jours', 90))
        date_debut = timezone.now().date() - timedelta(days=jours)

        if type_stat == 'taux_change':
            data = list(
                TauxChange.objects.filter(date__gte=date_debut)
                .order_by('date').values('date', 'usd_tnd')
            )
            return Response([{'date': str(d['date']), 'valeur': d['usd_tnd']} for d in data])

        elif type_stat in ['inflation', 'chomage', 'pib']:
            data = list(
                DonneesEconomiques.objects.filter(indicateur=type_stat)
                .order_by('date').values('date', 'valeur')
            )
            return Response([{'date': str(d['date']), 'valeur': d['valeur']} for d in data])

        elif type_stat == 'sentiment':
            data = list(
                AnalyseSentiment.objects.filter(date__gte=date_debut)
                .order_by('date').values('date', 'score_global', 'niveau_alerte')
            )
            return Response([
                {'date': str(d['date']), 'valeur': d['score_global'], 'niveau': d['niveau_alerte']}
                for d in data
            ])

        return Response([])
