"""
Commande Django pour peupler la base avec des donnees de demonstration realistes
Usage: python manage.py seed_demo
"""
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta, datetime
import random
import math


class Command(BaseCommand):
    help = 'Peuple la base de donnees avec des donnees de demonstration realistes'

    def handle(self, *args, **kwargs):
        self.stdout.write('Peuplement des donnees de demonstration...')
        self._seed_taux_change()
        self._seed_indicateurs()
        self._seed_actualites()
        self._seed_tendances()
        self._seed_sentiment()
        self._seed_score_risque()
        self._seed_alertes()
        self.stdout.write(self.style.SUCCESS('Donnees de demonstration creees avec succes!'))

    def _seed_taux_change(self):
        from apps.economic_data.models import TauxChange
        TauxChange.objects.all().delete()
        base_date = timezone.now().date()
        records = []
        for i in range(180, 0, -1):
            date = base_date - timedelta(days=i)
            tendance = i * 0.0008
            bruit = random.gauss(0, 0.005)
            saisonnalite = 0.02 * math.sin(2 * math.pi * i / 365)
            usd_tnd = max(2.9, min(3.5, 3.08 + tendance + bruit + saisonnalite))
            records.append(TauxChange(
                date=date,
                usd_tnd=round(usd_tnd, 4),
                eur_tnd=round(usd_tnd * 1.08, 4),
                source='BCT / Yahoo Finance'
            ))
        TauxChange.objects.bulk_create(records, ignore_conflicts=True)
        self.stdout.write(f'  {len(records)} entrees taux de change')

    def _seed_indicateurs(self):
        from apps.economic_data.models import DonneesEconomiques
        DonneesEconomiques.objects.all().delete()
        annee_actuelle = timezone.now().year
        donnees = [
            {'indicateur': 'inflation',        'valeurs': [4.9, 5.7, 6.7, 8.1, 9.3, 9.1], 'unite': '%'},
            {'indicateur': 'chomage',          'valeurs': [15.5, 15.3, 14.9, 15.3, 16.1, 16.4], 'unite': '%'},
            {'indicateur': 'pib',              'valeurs': [38.1, 39.5, 41.8, 44.2, 46.7, 45.9], 'unite': 'Mrd USD'},
            {'indicateur': 'balance_courante', 'valeurs': [-3.2, -4.1, -5.8, -6.2, -7.1, -6.8], 'unite': 'Mrd USD'},
            {'indicateur': 'dette_publique',   'valeurs': [71.2, 74.5, 78.3, 81.2, 83.7, 85.1], 'unite': '% PIB'},
        ]
        records = []
        for d in donnees:
            for i, valeur in enumerate(d['valeurs']):
                annee = annee_actuelle - (len(d['valeurs']) - 1 - i)
                records.append(DonneesEconomiques(
                    date=datetime(annee, 12, 31).date(),
                    source='World Bank / INS',
                    indicateur=d['indicateur'],
                    valeur=valeur,
                    unite=d['unite']
                ))
        DonneesEconomiques.objects.bulk_create(records, ignore_conflicts=True)
        self.stdout.write(f'  {len(records)} indicateurs economiques')

    def _seed_actualites(self):
        from apps.economic_data.models import ActualiteEconomique
        ActualiteEconomique.objects.all().delete()
        now = timezone.now()
        articles = [
            {'titre': 'La BCT maintient son taux directeur a 8% malgre les pressions inflationnistes',
             'description': 'Le Conseil de la Banque Centrale de Tunisie a decide de maintenir le taux directeur a 8%.',
             'source': 'Tunisie Numerique', 'sentiment': 'neutre', 'score_impact': 0.6, 'jours': 0},
            {'titre': 'Le dinar tunisien sous pression: USD/TND atteint 3.18',
             'description': 'Le taux de change du dinar tunisien face au dollar continue de se deprecier.',
             'source': 'Business News TN', 'sentiment': 'negatif', 'score_impact': -0.7, 'jours': 1},
            {'titre': 'Les exportations tunisiennes en hausse de 12% au premier trimestre',
             'description': 'Les exportations ont enregistre une progression notable, tirees par le secteur textile.',
             'source': 'TAP', 'sentiment': 'positif', 'score_impact': 0.8, 'jours': 2},
            {'titre': 'Inflation en legere baisse: 9.3% en glissement annuel selon l\'INS',
             'description': 'L\'INS annonce une legere deceleration de l\'inflation a 9.3%.',
             'source': 'INS Tunisie', 'sentiment': 'neutre', 'score_impact': 0.3, 'jours': 3},
            {'titre': 'Le FMI approuve un nouveau decaissement de 300 millions USD pour la Tunisie',
             'description': 'Le FMI a approuve un nouveau decaissement dans le cadre du programme d\'appui.',
             'source': 'Reuters Afrique', 'sentiment': 'positif', 'score_impact': 0.9, 'jours': 4},
            {'titre': 'Chomage des jeunes: un defi persistant pour l\'economie tunisienne',
             'description': 'Le taux de chomage des jeunes diplomes reste preoccupant, depassant les 30%.',
             'source': 'Le Temps', 'sentiment': 'negatif', 'score_impact': -0.5, 'jours': 5},
            {'titre': 'Investissements etrangers: la Tunisie attire 1.2 milliard USD en 2024',
             'description': 'Les investissements directs etrangers en Tunisie ont progresse de 8%.',
             'source': 'FIPA Tunisie', 'sentiment': 'positif', 'score_impact': 0.7, 'jours': 6},
            {'titre': 'Prix du carburant: nouvelle hausse prevue pour le mois prochain',
             'description': 'Le gouvernement envisage une revision a la hausse des prix des carburants.',
             'source': 'Mosaique FM', 'sentiment': 'negatif', 'score_impact': -0.6, 'jours': 7},
        ]
        records = []
        for art in articles:
            records.append(ActualiteEconomique(
                titre=art['titre'],
                description=art['description'],
                source=art['source'],
                url='#',
                sentiment=art['sentiment'],
                score_impact=art['score_impact'],
                date_publication=now - timedelta(days=art['jours'])
            ))
        ActualiteEconomique.objects.bulk_create(records)
        self.stdout.write(f'  {len(records)} actualites economiques')

    def _seed_tendances(self):
        from apps.economic_data.models import TendanceRecherche
        TendanceRecherche.objects.all().delete()
        base_date = timezone.now().date()
        mots_cles = {
            'dollar tunisie':          {'base': 65, 'tendance': 0.3},
            'prix essence tunisie':    {'base': 55, 'tendance': 0.2},
            'chomage tunisie':         {'base': 45, 'tendance': 0.1},
            'inflation tunisie':       {'base': 50, 'tendance': 0.25},
            'crise economique tunisie':{'base': 40, 'tendance': 0.35},
        }
        records = []
        for i in range(90, 0, -1):
            date = base_date - timedelta(days=i)
            for mot, config in mots_cles.items():
                score = config['base'] + config['tendance'] * (90 - i) + random.gauss(0, 5)
                score = max(0, min(100, int(score)))
                records.append(TendanceRecherche(
                    date=date,
                    mot_cle=mot,
                    score_tendance=score,
                    variation_semaine=round(random.gauss(2, 8), 1)
                ))
        TendanceRecherche.objects.bulk_create(records, ignore_conflicts=True)
        self.stdout.write(f'  {len(records)} tendances de recherche')

    def _seed_sentiment(self):
        from apps.ai_engine.models import AnalyseSentiment
        AnalyseSentiment.objects.all().delete()
        base_date = timezone.now().date()
        records = []
        for i in range(60, 0, -1):
            date = base_date - timedelta(days=i)
            score = -0.25 + random.gauss(0, 0.1) - (i * 0.001)
            score = max(-1, min(1, score))
            niveau = 'critique' if score < -0.6 else 'alerte' if score < -0.3 else 'attention' if score < 0 else 'normal'
            records.append(AnalyseSentiment(
                date=date,
                score_global=round(score, 4),
                score_news=round(score + random.gauss(0, 0.05), 4),
                score_tendances=round(score - 0.1 + random.gauss(0, 0.05), 4),
                niveau_alerte=niveau,
                mots_cles_negatifs=['inflation', 'crise', 'chomage', 'hausse des prix'],
                mots_cles_positifs=['investissement', 'croissance'],
            ))
        AnalyseSentiment.objects.bulk_create(records, ignore_conflicts=True)
        self.stdout.write(f'  {len(records)} analyses de sentiment')

    def _seed_score_risque(self):
        from apps.ai_engine.models import ScoreRisqueGlobal
        ScoreRisqueGlobal.objects.all().delete()
        today = timezone.now().date()
        ScoreRisqueGlobal.objects.create(
            date=today,
            score_risque=67.4,
            composante_change=72.0,
            composante_inflation=46.5,
            composante_sentiment=62.5,
            composante_tendances=55.0,
            niveau='alerte'
        )
        self.stdout.write('  Score de risque global cree')

    def _seed_alertes(self):
        from apps.ai_engine.models import AlerteEconomique
        AlerteEconomique.objects.all().delete()
        alertes = [
            {
                'titre': 'Depreciation acceleree du dinar tunisien',
                'description': 'Le taux USD/TND a progresse de +4.2% sur les 30 derniers jours, depassant le seuil d\'alerte de 3%.',
                'niveau': 'alerte',
                'indicateur_concerne': 'taux_change',
                'valeur_actuelle': 3.18,
                'seuil_depasse': 3.0,
                'recommandation': 'Surveiller les reserves de change et envisager des interventions de la BCT.',
            },
            {
                'titre': 'Inflation persistante au-dessus de 9%',
                'description': 'L\'inflation reste elevee a 9.3%, bien au-dessus de l\'objectif de 5% de la BCT.',
                'niveau': 'alerte',
                'indicateur_concerne': 'inflation',
                'valeur_actuelle': 9.3,
                'seuil_depasse': 7.0,
                'recommandation': 'Maintenir une politique monetaire restrictive et surveiller les prix alimentaires.',
            },
            {
                'titre': 'Hausse des recherches "crise economique" +67%',
                'description': 'Les tendances Google montrent une augmentation significative des recherches liees a la crise economique.',
                'niveau': 'attention',
                'indicateur_concerne': 'sentiment_social',
                'valeur_actuelle': 67.0,
                'seuil_depasse': 40.0,
                'recommandation': 'Renforcer la communication institutionnelle pour rassurer les citoyens.',
            },
        ]
        for a in alertes:
            AlerteEconomique.objects.create(**a)
        self.stdout.write(f'  {len(alertes)} alertes economiques')
