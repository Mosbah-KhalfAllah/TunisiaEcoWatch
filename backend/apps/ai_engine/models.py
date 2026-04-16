from django.db import models


class PredictionEconomique(models.Model):
    TYPES = [
        ('taux_change', 'Taux de Change'),
        ('inflation', 'Inflation'),
        ('chomage', 'Chômage'),
    ]
    NIVEAUX_CONFIANCE = [
        ('faible', 'Faible'),
        ('moyen', 'Moyen'),
        ('eleve', 'Élevé'),
    ]
    type_prediction = models.CharField(max_length=50, choices=TYPES)
    valeur_predite = models.FloatField()
    intervalle_bas = models.FloatField(null=True, blank=True)
    intervalle_haut = models.FloatField(null=True, blank=True)
    horizon_jours = models.IntegerField()
    date_prediction = models.DateField()
    date_cible = models.DateField()
    confiance = models.CharField(max_length=20, choices=NIVEAUX_CONFIANCE)
    score_confiance = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.type_prediction}: {self.valeur_predite} ({self.date_cible})"


class AnalyseSentiment(models.Model):
    date = models.DateField()
    score_global = models.FloatField()
    score_twitter = models.FloatField(null=True, blank=True)
    score_news = models.FloatField(null=True, blank=True)
    score_tendances = models.FloatField(null=True, blank=True)
    niveau_alerte = models.CharField(max_length=20, default='normal')
    mots_cles_negatifs = models.JSONField(default=list)
    mots_cles_positifs = models.JSONField(default=list)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Sentiment {self.date}: {self.score_global}"


class AlerteEconomique(models.Model):
    NIVEAUX = [
        ('info', 'Information'),
        ('attention', 'Attention'),
        ('alerte', 'Alerte'),
        ('critique', 'Critique'),
    ]
    titre = models.CharField(max_length=300)
    description = models.TextField()
    niveau = models.CharField(max_length=20, choices=NIVEAUX)
    indicateur_concerne = models.CharField(max_length=100)
    valeur_actuelle = models.FloatField(null=True, blank=True)
    seuil_depasse = models.FloatField(null=True, blank=True)
    recommandation = models.TextField(blank=True)
    est_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"[{self.niveau.upper()}] {self.titre}"


class ScoreRisqueGlobal(models.Model):
    date = models.DateField(unique=True)
    score_risque = models.FloatField()
    composante_change = models.FloatField(default=0)
    composante_inflation = models.FloatField(default=0)
    composante_sentiment = models.FloatField(default=0)
    composante_tendances = models.FloatField(default=0)
    niveau = models.CharField(max_length=20, default='normal')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"Risque {self.date}: {self.score_risque}%"
