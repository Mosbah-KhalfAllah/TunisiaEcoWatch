'use client'
import { useDashboard, useScoreRisque, usePredictions, useStats } from '@/hooks/useApi'
import { ScoreRisqueCard } from '@/components/dashboard/ScoreRisqueCard'
import { KPICard } from '@/components/dashboard/KPICard'
import { TauxChangeChart } from '@/components/charts/TauxChangeChart'
import { RadarRisque } from '@/components/charts/RadarRisque'
import { TendancesChart } from '@/components/charts/TendancesChart'
import { SentimentChart } from '@/components/charts/SentimentChart'
import { NiveauBadge, SentimentBadge } from '@/components/ui/Badge'
import { CardSkeleton, ChartSkeleton } from '@/components/ui/Skeleton'
import { Card, CardTitle } from '@/components/ui/Card'
import { formatDate } from '@/lib/utils'
import { AlertTriangle, CheckCircle, Info } from 'lucide-react'

export default function DashboardPage() {
  const { data: dashboard, isLoading: loadingDash } = useDashboard()
  const { data: scoreRisque, isLoading: loadingScore } = useScoreRisque()
  const { data: predictions } = usePredictions('taux_change', 90)
  const { data: sentimentStats } = useStats('sentiment', 60)

  if (loadingDash) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {[...Array(4)].map((_, i) => <CardSkeleton key={i} />)}
        </div>
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
          <ChartSkeleton />
          <ChartSkeleton />
          <ChartSkeleton />
        </div>
      </div>
    )
  }

  const d = dashboard
  const sr = scoreRisque

  return (
    <div className="space-y-6">

      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-black gradient-text">Tableau de Bord Économique</h1>
          <p className="text-sm text-gray-400 mt-1">
            Surveillance en temps réel — Tunisie 🇹🇳
            {d?.derniere_mise_a_jour && (
              <span className="ml-2 text-gray-600">
                · Mis à jour: {formatDate(d.derniere_mise_a_jour)}
              </span>
            )}
          </p>
        </div>
        {sr && <NiveauBadge niveau={sr.niveau} />}
      </div>

      {/* KPIs */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <KPICard
          titre="USD / Dinar Tunisien"
          valeur={d?.taux_change.valeur.toFixed(4) || '3.1200'}
          unite="TND"
          variation={d?.taux_change.variation}
          icon="💱"
          couleur="blue"
          description="Taux de change officiel BCT"
        />
        <KPICard
          titre="Taux d'Inflation"
          valeur={d?.indicateurs.inflation.toFixed(1) || '9.3'}
          unite="%"
          icon="📈"
          couleur={d && d.indicateurs.inflation > 8 ? 'red' : 'yellow'}
          description="Glissement annuel (INS)"
        />
        <KPICard
          titre="Taux de Chômage"
          valeur={d?.indicateurs.chomage.toFixed(1) || '16.1'}
          unite="%"
          icon="👥"
          couleur={d && d.indicateurs.chomage > 15 ? 'red' : 'yellow'}
          description="Données World Bank"
        />
        <KPICard
          titre="Taux Directeur BCT"
          valeur={d?.indicateurs.taux_directeur_bct.toFixed(1) || '8.0'}
          unite="%"
          icon="🏦"
          couleur="purple"
          description="Banque Centrale de Tunisie"
        />
      </div>

      {/* Graphique principal + Score risque */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <TauxChangeChart
          historique={d?.historique_taux || []}
          predictions={predictions || d?.predictions_taux || []}
        />
        {sr ? (
          <ScoreRisqueCard
            score={sr.score_risque}
            niveau={sr.niveau}
            composantes={sr.composantes}
          />
        ) : (
          <ScoreRisqueCard
            score={d?.score_risque.score || 62}
            niveau={d?.score_risque.niveau || 'alerte'}
          />
        )}
      </div>

      {/* Radar + Tendances + Sentiment */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        {sr?.composantes ? (
          <RadarRisque composantes={sr.composantes} />
        ) : (
          <RadarRisque composantes={{ change: 40, inflation: 46, sentiment: 50, tendances: 45 }} />
        )}
        <TendancesChart tendances={d?.tendances_recherche || {}} />
        {sentimentStats && sentimentStats.length > 0 ? (
          <SentimentChart data={sentimentStats} />
        ) : (
          <Card>
            <CardTitle>💬 Sentiment Social</CardTitle>
            <div className="flex flex-col items-center justify-center h-40 gap-3">
              {d?.sentiment && <SentimentBadge score={d.sentiment.score} />}
              <div className="flex flex-wrap gap-2 justify-center mt-2">
                {d?.sentiment.mots_negatifs.map((mot, i) => (
                  <span key={i} className="px-2 py-1 bg-red-500/20 text-red-400 text-xs rounded-full border border-red-500/30">
                    🔴 {mot}
                  </span>
                ))}
              </div>
            </div>
          </Card>
        )}
      </div>

      {/* Recommandations + Actualités */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-4">

        {/* Recommandations */}
        <Card>
          <CardTitle>🎯 Recommandations IA</CardTitle>
          <div className="space-y-2">
            {(sr?.recommandations || [
              '✅ Surveiller l\'évolution du dinar',
              '📊 Analyser les tendances sur 30 jours',
              '🤝 Consulter les partenaires économiques',
            ]).map((rec, i) => (
              <div key={i} className="flex items-start gap-2 p-2 rounded-lg bg-oracle-accent/30">
                <span className="text-sm text-gray-300">{rec}</span>
              </div>
            ))}
          </div>
        </Card>

        {/* Actualités */}
        <Card>
          <CardTitle>📰 Dernières Actualités</CardTitle>
          <div className="space-y-3">
            {(d?.actualites || []).slice(0, 4).map((actu, i) => (
              <div key={i} className="flex items-start gap-3 pb-3 border-b border-oracle-border last:border-0">
                <div className={`mt-1 w-2 h-2 rounded-full flex-shrink-0 ${
                  actu.sentiment === 'negatif' ? 'bg-red-400' :
                  actu.sentiment === 'positif' ? 'bg-green-400' : 'bg-gray-400'
                }`} />
                <div>
                  <p className="text-sm text-gray-200 leading-snug">{actu.titre}</p>
                  <p className="text-xs text-gray-500 mt-0.5">{actu.source} · {formatDate(actu.date)}</p>
                </div>
              </div>
            ))}
            {(!d?.actualites || d.actualites.length === 0) && (
              <p className="text-sm text-gray-500 text-center py-4">
                Aucune actualité disponible — Ajoutez votre clé NewsAPI
              </p>
            )}
          </div>
        </Card>
      </div>

      {/* Alertes corrélations */}
      {sr?.alertes_correlations && sr.alertes_correlations.length > 0 && (
        <Card glow="yellow">
          <CardTitle>⚡ Alertes de Corrélation Détectées</CardTitle>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {sr.alertes_correlations.map((alerte, i) => (
              <div key={i} className={`flex items-start gap-3 p-3 rounded-lg border ${
                alerte.niveau === 'critique' ? 'bg-red-500/10 border-red-500/30' :
                alerte.niveau === 'alerte' ? 'bg-orange-500/10 border-orange-500/30' :
                'bg-yellow-500/10 border-yellow-500/30'
              }`}>
                <AlertTriangle size={16} className={
                  alerte.niveau === 'critique' ? 'text-red-400 mt-0.5' :
                  alerte.niveau === 'alerte' ? 'text-orange-400 mt-0.5' : 'text-yellow-400 mt-0.5'
                } />
                <div>
                  <p className="text-sm text-gray-200">{alerte.message}</p>
                  <p className="text-xs text-gray-500 mt-1">Probabilité: {alerte.probabilite.toFixed(0)}%</p>
                </div>
              </div>
            ))}
          </div>
        </Card>
      )}
    </div>
  )
}
