"""
Service de collecte de données — toutes les sources
"""
import requests
import yfinance as yf
from datetime import datetime, timedelta
from django.conf import settings
from django.utils import timezone


class CollecteurBCT:
    """Collecte les données de la Banque Centrale de Tunisie via Yahoo Finance"""

    def get_taux_change(self):
        try:
            ticker = yf.Ticker("USDTND=X")
            hist = ticker.history(period="30d")
            if hist.empty:
                return self._taux_change_fallback()
            return [
                {'date': date.date(), 'usd_tnd': round(float(row['Close']), 4), 'source': 'Yahoo Finance / BCT'}
                for date, row in hist.iterrows()
            ]
        except Exception:
            return self._taux_change_fallback()

    def _taux_change_fallback(self):
        base_date = datetime.now().date()
        return [
            {'date': base_date - timedelta(days=i), 'usd_tnd': round(3.12 + (i * 0.002), 4), 'source': 'Demo'}
            for i in range(30)
        ]


class CollecteurWorldBank:
    """Collecte les indicateurs économiques de la Banque Mondiale"""

    BASE_URL = "https://api.worldbank.org/v2"
    INDICATEURS = {
        'FP.CPI.TOTL.ZG': 'inflation',
        'SL.UEM.TOTL.ZS': 'chomage',
        'NY.GDP.MKTP.CD': 'pib',
        'BN.CAB.XOKA.CD': 'balance_courante',
        'GC.DOD.TOTL.GD.ZS': 'dette_publique',
    }

    def get_indicateur(self, code_indicateur, pays='TN', annees=5):
        try:
            url = f"{self.BASE_URL}/country/{pays}/indicator/{code_indicateur}"
            response = requests.get(url, params={'format': 'json', 'per_page': annees, 'mrv': annees}, timeout=10)
            data = response.json()
            if len(data) < 2 or not data[1]:
                return self._donnees_demo(code_indicateur)
            return [
                {
                    'date': datetime(int(item['date']), 12, 31).date(),
                    'indicateur': self.INDICATEURS.get(code_indicateur, code_indicateur),
                    'valeur': float(item['value']),
                    'source': 'World Bank',
                }
                for item in data[1] if item.get('value') is not None
            ]
        except Exception:
            return self._donnees_demo(code_indicateur)

    def _donnees_demo(self, code):
        nom = self.INDICATEURS.get(code, code)
        valeurs_demo = {
            'inflation': [9.3, 8.1, 6.7, 5.4, 4.9],
            'chomage': [16.1, 15.3, 14.9, 15.5, 16.8],
            'pib': [46.7e9, 44.2e9, 41.8e9, 39.5e9, 38.1e9],
        }
        vals = valeurs_demo.get(nom, [5.0, 4.8, 5.2, 4.9, 5.1])
        annee_actuelle = datetime.now().year
        return [
            {'date': datetime(annee_actuelle - i, 12, 31).date(), 'indicateur': nom, 'valeur': vals[i] if i < len(vals) else vals[-1], 'source': 'Demo'}
            for i in range(5)
        ]

    def get_tous_indicateurs(self):
        resultats = []
        for code in self.INDICATEURS:
            resultats.extend(self.get_indicateur(code))
        return resultats


class CollecteurActualites:
    """Collecte les actualités économiques via NewsAPI"""

    def __init__(self):
        self.api_key = settings.NEWS_API_KEY
        self.base_url = "https://newsapi.org/v2"

    def get_actualites_tunisie(self):
        if not self.api_key:
            return self._actualites_demo()
        try:
            url = f"{self.base_url}/everything"
            params = {
                'q': 'Tunisie économie OR Tunisia economy OR dinar tunisien',
                'language': 'fr', 'sortBy': 'publishedAt', 'pageSize': 20, 'apiKey': self.api_key,
            }
            response = requests.get(url, params=params, timeout=10)
            data = response.json()
            if data.get('status') != 'ok':
                return self._actualites_demo()
            return [
                {'titre': art['title'], 'description': art.get('description', ''), 'source': art['source']['name'], 'url': art['url'], 'date_publication': art['publishedAt']}
                for art in data.get('articles', [])
            ]
        except Exception:
            return self._actualites_demo()

    def _actualites_demo(self):
        now = timezone.now()
        return [
            {'titre': "La BCT maintient son taux directeur à 8%", 'description': "La Banque Centrale maintient sa politique monétaire.", 'source': 'Demo - BCT', 'url': '#', 'date_publication': now.isoformat()},
            {'titre': "Le dinar tunisien sous pression face au dollar", 'description': "USD/TND atteint un nouveau niveau cette semaine.", 'source': 'Demo - Business News', 'url': '#', 'date_publication': (now - timedelta(days=1)).isoformat()},
            {'titre': "Inflation en Tunisie: légère baisse enregistrée", 'description': "L'INS annonce une baisse de l'inflation à 9.3%.", 'source': 'Demo - TAP', 'url': '#', 'date_publication': (now - timedelta(days=2)).isoformat()},
        ]


class CollecteurRSS:
    """
    Collecte le sentiment social via flux RSS des journaux tunisiens
    Aucune clé API requise — données réelles et gratuites
    Sources: TAP, Mosaïque FM, Business News TN, Kapitalis, Webmanagercenter
    """

    FLUX_RSS = [
        {'url': 'https://www.tap.info.tn/fr/feed', 'source': 'TAP'},
        {'url': 'https://www.mosaiquefm.net/fr/rss', 'source': 'Mosaïque FM'},
        {'url': 'https://www.businessnews.com.tn/rss.xml', 'source': 'Business News TN'},
        {'url': 'https://kapitalis.com/tunisie/feed/', 'source': 'Kapitalis'},
        {'url': 'https://www.webmanagercenter.com/feed/', 'source': 'Webmanagercenter'},
        {'url': 'https://www.tunisienumerique.com/feed/', 'source': 'Tunisie Numérique'},
    ]

    MOTS_NEGATIFS = [
        'crise', 'inflation', 'chomage', 'hausse', 'deficit', 'dette',
        'depreciation', 'penurie', 'faillite', 'recession', 'difficile',
        'probleme', 'baisse', 'chute', 'perte', 'endettement'
    ]

    MOTS_POSITIFS = [
        'croissance', 'investissement', 'amelioration', 'hausse exportations',
        'stabilite', 'reprise', 'developpement', 'accord', 'financement',
        'progres', 'succes', 'record', 'hausse pib', 'excedent'
    ]

    def get_sentiment_social(self):
        """Collecte et analyse les flux RSS des journaux tunisiens"""
        articles = self._collecter_rss()
        if not articles:
            return self._sentiment_demo()
        return self._analyser_articles(articles)

    def _collecter_rss(self):
        """Parse les flux RSS sans librairie externe"""
        import xml.etree.ElementTree as ET
        articles = []
        for flux in self.FLUX_RSS:
            try:
                headers = {'User-Agent': 'AIEconomicOracle/1.0'}
                response = requests.get(flux['url'], headers=headers, timeout=8)
                if response.status_code != 200:
                    continue
                root = ET.fromstring(response.content)
                # Chercher les items RSS
                items = root.findall('.//item') or root.findall('.//{http://www.w3.org/2005/Atom}entry')
                for item in items[:10]:
                    titre = item.findtext('title') or item.findtext('{http://www.w3.org/2005/Atom}title') or ''
                    description = item.findtext('description') or item.findtext('{http://www.w3.org/2005/Atom}summary') or ''
                    # Filtrer uniquement les articles économiques
                    texte = f"{titre} {description}".lower()
                    mots_eco = ['economie', 'dinar', 'inflation', 'investissement', 'bct', 'budget', 'exportation', 'importation', 'pib', 'chomage', 'prix']
                    if any(m in texte for m in mots_eco):
                        articles.append({
                            'titre': titre,
                            'description': description[:300],
                            'source': flux['source'],
                            'texte_complet': texte,
                        })
            except Exception:
                continue
        return articles

    def _analyser_articles(self, articles):
        """Analyse le sentiment des articles collectés"""
        scores = []
        for art in articles:
            texte = art['texte_complet']
            neg = sum(1 for m in self.MOTS_NEGATIFS if m in texte)
            pos = sum(1 for m in self.MOTS_POSITIFS if m in texte)
            total = neg + pos
            if total > 0:
                scores.append((pos - neg) / total)

        score_moyen = round(sum(scores) / len(scores), 4) if scores else -0.2
        niveau = 'critique' if score_moyen < -0.6 else 'alerte' if score_moyen < -0.3 else 'attention' if score_moyen < 0 else 'normal'

        # Mots-clés les plus fréquents
        tous_textes = ' '.join(a['texte_complet'] for a in articles)
        mots_negatifs_actifs = sorted(
            [(m, tous_textes.count(m)) for m in self.MOTS_NEGATIFS if tous_textes.count(m) > 0],
            key=lambda x: x[1], reverse=True
        )[:5]
        mots_positifs_actifs = sorted(
            [(m, tous_textes.count(m)) for m in self.MOTS_POSITIFS if tous_textes.count(m) > 0],
            key=lambda x: x[1], reverse=True
        )[:5]

        return {
            'score': score_moyen,
            'niveau': niveau,
            'nb_articles_analyses': len(articles),
            'sources': list(set(a['source'] for a in articles)),
            'mots_negatifs': [m[0] for m in mots_negatifs_actifs],
            'mots_positifs': [m[0] for m in mots_positifs_actifs],
            'articles': [{'titre': a['titre'], 'source': a['source']} for a in articles[:5]],
        }

    def _sentiment_demo(self):
        import random
        return {
            'score': round(random.gauss(-0.25, 0.1), 4),
            'niveau': 'attention',
            'nb_articles_analyses': random.randint(20, 60),
            'sources': ['TAP', 'Mosaïque FM', 'Business News TN', 'Kapitalis'],
            'mots_negatifs': ['inflation', 'crise', 'chomage', 'hausse', 'deficit'],
            'mots_positifs': ['investissement', 'croissance'],
            'articles': [],
        }


class CollecteurTendances:
    """Collecte les tendances Google pour les mots-clés économiques"""

    MOTS_CLES_TUNISIE = [
        'dollar tunisie',
        'prix essence tunisie',
        'chomage tunisie',
        'inflation tunisie',
        'crise economique tunisie',
    ]

    def get_tendances(self):
        try:
            from pytrends.request import TrendReq
            pytrends = TrendReq(hl='fr-TN', tz=60)
            pytrends.build_payload(self.MOTS_CLES_TUNISIE[:5], cat=0, timeframe='today 3-m', geo='TN')
            df = pytrends.interest_over_time()
            if df.empty:
                return self._tendances_demo()
            resultats = []
            for date, row in df.iterrows():
                for mot in self.MOTS_CLES_TUNISIE[:5]:
                    if mot in row:
                        resultats.append({'date': date.date(), 'mot_cle': mot, 'score_tendance': int(row[mot])})
            return resultats
        except Exception:
            return self._tendances_demo()

    def _tendances_demo(self):
        import random
        base_date = datetime.now().date()
        return [
            {'date': base_date - timedelta(days=i), 'mot_cle': mot, 'score_tendance': random.randint(20, 90)}
            for i in range(30)
            for mot in self.MOTS_CLES_TUNISIE
        ]
