"""
Moteur IA — 3 modèles: Sentiment, Prédiction, Corrélation
Utilise des modèles gratuits: Prophet + HuggingFace
"""
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from django.utils import timezone


class AnalyseurSentiment:
    """
    Analyse le sentiment économique via HuggingFace (gratuit)
    Modèle: cardiffnlp/twitter-xlm-roberta-base-sentiment (multilingue)
    """

    MOTS_CRISE_ARABE = [
        'غلاء', 'بطالة', 'أزمة', 'ارتفاع الأسعار', 'فقر', 'ديون'
    ]
    MOTS_CRISE_FRANCAIS = [
        'crise', 'chômage', 'inflation', 'hausse des prix', 'faillite', 'récession'
    ]
    MOTS_POSITIFS = [
        'croissance', 'investissement', 'développement', 'reprise', 'stabilité'
    ]

    def __init__(self):
        self.pipeline = None
        self._charger_modele()

    def _charger_modele(self):
        """Charge le modèle HuggingFace gratuit"""
        try:
            from transformers import pipeline
            self.pipeline = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-xlm-roberta-base-sentiment",
                return_all_scores=True
            )
        except Exception:
            self.pipeline = None

    def analyser_texte(self, texte):
        """Retourne un score entre -1 et +1"""
        if self.pipeline:
            try:
                resultats = self.pipeline(texte[:512])[0]
                scores = {r['label']: r['score'] for r in resultats}
                score = scores.get('positive', 0) - scores.get('negative', 0)
                return round(score, 4)
            except Exception:
                pass
        return self._analyser_par_mots_cles(texte)

    def _analyser_par_mots_cles(self, texte):
        """Fallback: analyse par mots-clés"""
        texte_lower = texte.lower()
        score_negatif = sum(1 for mot in self.MOTS_CRISE_FRANCAIS + self.MOTS_CRISE_ARABE
                           if mot in texte_lower)
        score_positif = sum(1 for mot in self.MOTS_POSITIFS if mot in texte_lower)
        total = score_negatif + score_positif
        if total == 0:
            return 0.0
        return round((score_positif - score_negatif) / total, 4)

    def analyser_corpus(self, textes):
        """Analyse une liste de textes et retourne le score moyen"""
        if not textes:
            return 0.0
        scores = [self.analyser_texte(t) for t in textes]
        return round(np.mean(scores), 4)

    def detecter_mots_cles_actifs(self, textes):
        """Détecte les mots-clés négatifs les plus fréquents"""
        tous_textes = ' '.join(textes).lower()
        negatifs = [(mot, tous_textes.count(mot))
                   for mot in self.MOTS_CRISE_FRANCAIS + self.MOTS_CRISE_ARABE
                   if tous_textes.count(mot) > 0]
        positifs = [(mot, tous_textes.count(mot))
                   for mot in self.MOTS_POSITIFS
                   if tous_textes.count(mot) > 0]
        return {
            'negatifs': sorted(negatifs, key=lambda x: x[1], reverse=True)[:5],
            'positifs': sorted(positifs, key=lambda x: x[1], reverse=True)[:5],
        }


class PredicteurSeriesTemporelles:
    """
    Prédictions avec Prophet (Meta, gratuit)
    Prédit: taux de change, inflation, chômage
    """

    def predire(self, donnees_historiques, horizon_jours=90):
        """
        donnees_historiques: liste de {'date': date, 'valeur': float}
        Retourne les prédictions pour les prochains horizon_jours jours
        """
        if len(donnees_historiques) < 5:
            return self._prediction_lineaire_simple(donnees_historiques, horizon_jours)

        try:
            from prophet import Prophet
            df = pd.DataFrame([
                {'ds': pd.Timestamp(d['date']), 'y': float(d['valeur'])}
                for d in donnees_historiques
            ])
            df = df.sort_values('ds').drop_duplicates('ds')

            modele = Prophet(
                yearly_seasonality=True,
                weekly_seasonality=False,
                daily_seasonality=False,
                interval_width=0.80,
                changepoint_prior_scale=0.05,
            )
            modele.fit(df)

            futur = modele.make_future_dataframe(periods=horizon_jours)
            forecast = modele.predict(futur)

            predictions = forecast[forecast['ds'] > df['ds'].max()][
                ['ds', 'yhat', 'yhat_lower', 'yhat_upper']
            ]

            return [
                {
                    'date': row['ds'].date(),
                    'valeur': round(float(row['yhat']), 4),
                    'intervalle_bas': round(float(row['yhat_lower']), 4),
                    'intervalle_haut': round(float(row['yhat_upper']), 4),
                }
                for _, row in predictions.iterrows()
            ]
        except Exception:
            return self._prediction_lineaire_simple(donnees_historiques, horizon_jours)

    def _prediction_lineaire_simple(self, donnees, horizon_jours):
        """Fallback: régression linéaire simple"""
        if not donnees:
            return []
        valeurs = [d['valeur'] for d in donnees[-10:]]
        tendance = (valeurs[-1] - valeurs[0]) / max(len(valeurs) - 1, 1)
        derniere_valeur = valeurs[-1]
        derniere_date = donnees[-1]['date']
        if isinstance(derniere_date, str):
            derniere_date = datetime.strptime(derniere_date, '%Y-%m-%d').date()

        return [
            {
                'date': derniere_date + timedelta(days=i + 1),
                'valeur': round(derniere_valeur + tendance * (i + 1), 4),
                'intervalle_bas': round(derniere_valeur + tendance * (i + 1) * 0.95, 4),
                'intervalle_haut': round(derniere_valeur + tendance * (i + 1) * 1.05, 4),
            }
            for i in range(0, horizon_jours, 7)
        ]


class MoteurCorrelation:
    """
    Détecte les corrélations entre indicateurs
    et génère des alertes précoces
    """

    SEUILS_ALERTE = {
        'usd_tnd': {'variation_pct': 5.0, 'niveau': 'alerte'},
        'inflation': {'valeur_max': 10.0, 'niveau': 'critique'},
        'chomage': {'valeur_max': 18.0, 'niveau': 'alerte'},
        'sentiment_negatif': {'seuil': -0.5, 'niveau': 'attention'},
        'tendance_crise': {'variation_pct': 40.0, 'niveau': 'alerte'},
    }

    def calculer_score_risque(self, donnees):
        """
        Calcule un score de risque global 0-100
        donnees: dict avec les différents indicateurs
        """
        composantes = {}

        # Composante taux de change
        if 'taux_change' in donnees and len(donnees['taux_change']) >= 2:
            taux = donnees['taux_change']
            variation = abs(taux[-1] - taux[0]) / taux[0] * 100
            composantes['change'] = min(variation * 10, 100)
        else:
            composantes['change'] = 30.0

        # Composante inflation
        if 'inflation' in donnees and donnees['inflation']:
            inflation = donnees['inflation'][-1] if donnees['inflation'] else 9.3
            composantes['inflation'] = min(inflation * 5, 100)
        else:
            composantes['inflation'] = 46.5

        # Composante sentiment
        if 'sentiment' in donnees:
            sentiment = donnees['sentiment']
            composantes['sentiment'] = max(0, (-sentiment + 1) * 50)
        else:
            composantes['sentiment'] = 50.0

        # Composante tendances de recherche
        if 'tendances_crise' in donnees and donnees['tendances_crise']:
            score_moyen = np.mean(donnees['tendances_crise'])
            composantes['tendances'] = min(score_moyen, 100)
        else:
            composantes['tendances'] = 45.0

        # Score pondéré
        poids = {'change': 0.35, 'inflation': 0.30, 'sentiment': 0.20, 'tendances': 0.15}
        score_global = sum(composantes[k] * poids[k] for k in composantes)

        return {
            'score_global': round(score_global, 1),
            'composantes': {k: round(v, 1) for k, v in composantes.items()},
            'niveau': self._determiner_niveau(score_global),
        }

    def _determiner_niveau(self, score):
        if score >= 75:
            return 'critique'
        elif score >= 55:
            return 'alerte'
        elif score >= 35:
            return 'attention'
        return 'normal'

    def detecter_correlations(self, donnees_historiques):
        """Détecte les patterns de corrélation entre indicateurs"""
        alertes = []

        taux = donnees_historiques.get('taux_change', [])
        if len(taux) >= 7:
            variation_semaine = (taux[-1] - taux[-7]) / taux[-7] * 100
            if abs(variation_semaine) > 3:
                alertes.append({
                    'type': 'correlation_change',
                    'message': f"Variation USD/TND de {variation_semaine:+.1f}% sur 7 jours",
                    'niveau': 'alerte' if abs(variation_semaine) > 5 else 'attention',
                    'probabilite': min(abs(variation_semaine) * 10, 95),
                })

        tendances = donnees_historiques.get('tendances_crise', [])
        if len(tendances) >= 14:
            variation_tendance = (np.mean(tendances[-7:]) - np.mean(tendances[-14:-7]))
            variation_pct = variation_tendance / max(np.mean(tendances[-14:-7]), 1) * 100
            if variation_pct > 30:
                alertes.append({
                    'type': 'correlation_sentiment',
                    'message': f"Recherches 'crise économique' en hausse de {variation_pct:.0f}%",
                    'niveau': 'alerte',
                    'probabilite': min(variation_pct * 1.5, 90),
                })

        return alertes

    def generer_recommandations(self, score_risque, niveau):
        """Génère des recommandations basées sur le niveau de risque"""
        recommandations = {
            'critique': [
                "⚠️ Diversifier les réserves de change immédiatement",
                "📊 Réviser la politique monétaire en urgence",
                "🏦 Renforcer les réserves de la BCT",
                "📢 Communication transparente avec les marchés",
            ],
            'alerte': [
                "📈 Surveiller de près l'évolution du dinar",
                "💼 Préparer des mesures de stabilisation",
                "🔍 Analyser les flux de capitaux",
                "📋 Mettre à jour les prévisions budgétaires",
            ],
            'attention': [
                "👁️ Maintenir une surveillance accrue",
                "📊 Analyser les tendances sur 30 jours",
                "🤝 Consulter les partenaires économiques",
            ],
            'normal': [
                "✅ Situation économique stable",
                "📈 Continuer le suivi des indicateurs",
                "🎯 Maintenir les objectifs de croissance",
            ],
        }
        return recommandations.get(niveau, recommandations['normal'])
