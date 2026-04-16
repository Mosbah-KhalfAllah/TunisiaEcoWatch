from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.utils import timezone
from datetime import timedelta
from .models import TauxChange, DonneesEconomiques, SentimentSocial, TendanceRecherche, ActualiteEconomique
from .serializers import (
    TauxChangeSerializer, DonneesEconomiquesSerializer,
    SentimentSocialSerializer, TendanceRechercheSerializer,
    ActualiteEconomiqueSerializer
)
from .services import CollecteurBCT, CollecteurWorldBank, CollecteurActualites, CollecteurTendances


class TauxChangeView(APIView):
    def get(self, request):
        jours = int(request.query_params.get('jours', 30))
        date_debut = timezone.now().date() - timedelta(days=jours)
        donnees = TauxChange.objects.filter(date__gte=date_debut)
        if not donnees.exists():
            self._collecter_et_sauvegarder()
            donnees = TauxChange.objects.filter(date__gte=date_debut)
        serializer = TauxChangeSerializer(donnees, many=True)
        return Response(serializer.data)

    def _collecter_et_sauvegarder(self):
        collecteur = CollecteurBCT()
        donnees = collecteur.get_taux_change()
        for d in donnees:
            TauxChange.objects.get_or_create(
                date=d['date'],
                defaults={'usd_tnd': d['usd_tnd'], 'source': d['source']}
            )


class IndicateursEconomiquesView(APIView):
    def get(self, request):
        indicateur = request.query_params.get('indicateur', None)
        qs = DonneesEconomiques.objects.all()
        if indicateur:
            qs = qs.filter(indicateur=indicateur)
        if not qs.exists():
            self._collecter_et_sauvegarder()
            qs = DonneesEconomiques.objects.all()
            if indicateur:
                qs = qs.filter(indicateur=indicateur)
        serializer = DonneesEconomiquesSerializer(qs[:50], many=True)
        return Response(serializer.data)

    def _collecter_et_sauvegarder(self):
        collecteur = CollecteurWorldBank()
        donnees = collecteur.get_tous_indicateurs()
        for d in donnees:
            DonneesEconomiques.objects.get_or_create(
                date=d['date'],
                source=d['source'],
                indicateur=d['indicateur'],
                defaults={'valeur': d['valeur']}
            )


class ActualitesView(APIView):
    def get(self, request):
        actualites = ActualiteEconomique.objects.all()[:20]
        if not actualites.exists():
            self._collecter_et_sauvegarder()
            actualites = ActualiteEconomique.objects.all()[:20]
        serializer = ActualiteEconomiqueSerializer(actualites, many=True)
        return Response(serializer.data)

    def _collecter_et_sauvegarder(self):
        from .services import CollecteurActualites
        from django.utils.dateparse import parse_datetime
        collecteur = CollecteurActualites()
        articles = collecteur.get_actualites_tunisie()
        for art in articles:
            date_pub = parse_datetime(art['date_publication']) or timezone.now()
            ActualiteEconomique.objects.get_or_create(
                titre=art['titre'][:500],
                defaults={
                    'description': art.get('description', ''),
                    'source': art['source'],
                    'url': art.get('url', ''),
                    'date_publication': date_pub,
                }
            )


class TendancesView(APIView):
    def get(self, request):
        tendances = TendanceRecherche.objects.all()[:100]
        if not tendances.exists():
            self._collecter_et_sauvegarder()
            tendances = TendanceRecherche.objects.all()[:100]
        serializer = TendanceRechercheSerializer(tendances, many=True)
        return Response(serializer.data)

    def _collecter_et_sauvegarder(self):
        collecteur = CollecteurTendances()
        donnees = collecteur.get_tendances()
        for d in donnees:
            TendanceRecherche.objects.get_or_create(
                date=d['date'],
                mot_cle=d['mot_cle'],
                defaults={'score_tendance': d['score_tendance']}
            )


@api_view(['POST'])
def collecter_toutes_donnees(request):
    """Endpoint pour déclencher la collecte manuelle"""
    try:
        # Taux de change
        collecteur_bct = CollecteurBCT()
        taux = collecteur_bct.get_taux_change()
        for d in taux:
            TauxChange.objects.get_or_create(
                date=d['date'],
                defaults={'usd_tnd': d['usd_tnd'], 'source': d['source']}
            )

        # Indicateurs World Bank
        collecteur_wb = CollecteurWorldBank()
        indicateurs = collecteur_wb.get_tous_indicateurs()
        for d in indicateurs:
            DonneesEconomiques.objects.get_or_create(
                date=d['date'], source=d['source'], indicateur=d['indicateur'],
                defaults={'valeur': d['valeur']}
            )

        # Actualités
        collecteur_news = CollecteurActualites()
        articles = collecteur_news.get_actualites_tunisie()
        from django.utils.dateparse import parse_datetime
        for art in articles:
            date_pub = parse_datetime(art['date_publication']) or timezone.now()
            ActualiteEconomique.objects.get_or_create(
                titre=art['titre'][:500],
                defaults={
                    'description': art.get('description', ''),
                    'source': art['source'],
                    'url': art.get('url', ''),
                    'date_publication': date_pub,
                }
            )

        # Tendances
        collecteur_trends = CollecteurTendances()
        tendances = collecteur_trends.get_tendances()
        for d in tendances:
            TendanceRecherche.objects.get_or_create(
                date=d['date'], mot_cle=d['mot_cle'],
                defaults={'score_tendance': d['score_tendance']}
            )

        return Response({'status': 'succès', 'message': 'Données collectées avec succès'})
    except Exception as e:
        return Response({'status': 'erreur', 'message': str(e)}, status=500)
