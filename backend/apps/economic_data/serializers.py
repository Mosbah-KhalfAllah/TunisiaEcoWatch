from rest_framework import serializers
from .models import DonneesEconomiques, TauxChange, SentimentSocial, TendanceRecherche, ActualiteEconomique


class TauxChangeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TauxChange
        fields = '__all__'


class DonneesEconomiquesSerializer(serializers.ModelSerializer):
    class Meta:
        model = DonneesEconomiques
        fields = '__all__'


class SentimentSocialSerializer(serializers.ModelSerializer):
    class Meta:
        model = SentimentSocial
        fields = '__all__'


class TendanceRechercheSerializer(serializers.ModelSerializer):
    class Meta:
        model = TendanceRecherche
        fields = '__all__'


class ActualiteEconomiqueSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActualiteEconomique
        fields = '__all__'
