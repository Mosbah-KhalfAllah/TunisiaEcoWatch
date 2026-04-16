from django.db import models

class DonneesEconomiques(models.Model):
    date = models.DateField()
    source = models.CharField(max_length=100)
    indicateur = models.CharField(max_length=200)
    valeur = models.FloatField()
    unite = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        unique_together = ['date', 'source', 'indicateur']

    def __str__(self):
        return f"{self.indicateur} — {self.date}: {self.valeur}"


class TauxChange(models.Model):
    date = models.DateField()
    usd_tnd = models.FloatField(help_text="Dollar / Dinar Tunisien")
    eur_tnd = models.FloatField(null=True, blank=True)
    source = models.CharField(max_length=100, default='BCT')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"USD/TND {self.usd_tnd} — {self.date}"


class SentimentSocial(models.Model):
    date = models.DateField()
    mot_cle = models.CharField(max_length=100)
    score_sentiment = models.FloatField(help_text="-1 négatif, +1 positif")
    volume_mentions = models.IntegerField(default=0)
    source = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.mot_cle}: {self.score_sentiment} ({self.date})"


class TendanceRecherche(models.Model):
    date = models.DateField()
    mot_cle = models.CharField(max_length=100)
    score_tendance = models.IntegerField(help_text="0-100 Google Trends")
    variation_semaine = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return f"{self.mot_cle}: {self.score_tendance} ({self.date})"


class ActualiteEconomique(models.Model):
    SENTIMENT_CHOICES = [
        ('positif', 'Positif'),
        ('negatif', 'Négatif'),
        ('neutre', 'Neutre'),
    ]
    titre = models.CharField(max_length=500)
    description = models.TextField(blank=True)
    source = models.CharField(max_length=200)
    url = models.URLField(blank=True)
    sentiment = models.CharField(max_length=20, choices=SENTIMENT_CHOICES, default='neutre')
    score_impact = models.FloatField(default=0.0)
    date_publication = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre[:80]
