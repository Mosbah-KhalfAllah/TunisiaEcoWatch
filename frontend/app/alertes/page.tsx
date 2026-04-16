'use client'
import { useAlertes, useScoreRisque, useSentiment } from '@/hooks/useApi'
import { Card, CardTitle } from '@/components/ui/Card'
import { NiveauBadge } from '@/components/ui/Badge'
import { CardSkeleton } from '@/components/ui/Skeleton'
import { formatDate } from '@/lib/utils'
import { AlertTriangle, Bell, CheckCircle, Info, Zap } from 'lucide-react'

const ICONES_NIVEAU: Record<string, React.ReactNode> = {
  critique: <AlertTriangle size={18} className="text-red-400" />,
  alerte:   <Zap size={18} className="text-orange-400" />,
  attention:<Bell size={18} className="text-yellow-400" />,
  info:     <Info size={18} className="text-blue-400" />,
}

export default function AlertesPage() {
  const { data: alertes, isLoading: loadingAlertes } = useAlertes()
  const { data: scoreRisque, isLoading: loadingScore } = useScoreRisque()
  const { data: sentiment } = useSentiment()

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-black gradient-text">Alertes & Signaux</h1>
        <p className="text-sm text-gray-400 mt-1">Détection automatique des risques économiques</p>
      </div>

      {/* Score risque global */}
      {loadingScore ? <CardSkeleton /> : scoreRisque && (
        <Card glow={scoreRisque.niveau === 'critique' ? 'red' : scoreRisque.niveau === 'alerte' ? 'yellow' : 'blue'} animated>
          <div className="flex items-center justify-between">
            <div>
              <CardTitle>Score de Risque Global</CardTitle>
              <div className="flex items-center gap-4">
                <span className="text-4xl font-black text-white">{scoreRisque.score_risque.toFixed(0)}%</span>
                <NiveauBadge niveau={scoreRisque.niveau} />
              </div>
            </div>
            <div className="text-6xl">
              {scoreRisque.niveau === 'critique' ? '🚨' :
               scoreRisque.niveau === 'alerte' ? '⚠️' :
               scoreRisque.niveau === 'attention' ? '👁️' : '✅'}
            </div>
          </div>
        </Card>
      )}

      {/* Alertes de corrélation */}
      {scoreRisque?.alertes_correlations && scoreRisque.alertes_correlations.length > 0 && (
        <div>
          <h2 className="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-3">
            ⚡ Alertes de Corrélation Détectées
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
            {scoreRisque.alertes_correlations.map((alerte, i) => (
              <Card key={i} className={`border ${
                alerte.niveau === 'critique' ? 'border-red-500/30 bg-red-500/5' :
                alerte.niveau === 'alerte' ? 'border-orange-500/30 bg-orange-500/5' :
                'border-yellow-500/30 bg-yellow-500/5'
              }`}>
                <div className="flex items-start gap-3">
                  {ICONES_NIVEAU[alerte.niveau] || ICONES_NIVEAU.info}
                  <div>
                    <p className="text-sm font-medium text-gray-200">{alerte.message}</p>
                    <div className="flex items-center gap-3 mt-2">
                      <NiveauBadge niveau={alerte.niveau} size="sm" />
                      <span className="text-xs text-gray-500">
                        Probabilité: <span className="text-white font-semibold">{alerte.probabilite.toFixed(0)}%</span>
                      </span>
                    </div>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        </div>
      )}

      {/* Alertes base de données */}
      <div>
        <h2 className="text-sm font-semibold text-gray-400 uppercase tracking-wider mb-3">
          🔔 Alertes Actives
        </h2>
        {loadingAlertes ? (
          <div className="space-y-3">
            {[...Array(3)].map((_, i) => <CardSkeleton key={i} />)}
          </div>
        ) : (alertes || []).length > 0 ? (
          <div className="space-y-3">
            {alertes.map((alerte: any) => (
              <Card key={alerte.id} className={`border ${
                alerte.niveau === 'critique' ? 'border-red-500/30' :
                alerte.niveau === 'alerte' ? 'border-orange-500/30' :
                alerte.niveau === 'attention' ? 'border-yellow-500/30' : 'border-blue-500/30'
              }`}>
                <div className="flex items-start gap-3">
                  {ICONES_NIVEAU[alerte.niveau] || ICONES_NIVEAU.info}
                  <div className="flex-1">
                    <div className="flex items-center justify-between gap-2">
                      <h3 className="text-sm font-semibold text-gray-200">{alerte.titre}</h3>
                      <NiveauBadge niveau={alerte.niveau} size="sm" />
                    </div>
                    <p className="text-xs text-gray-400 mt-1">{alerte.description}</p>
                    {alerte.recommandation && (
                      <div className="mt-2 p-2 bg-oracle-accent/30 rounded-lg">
                        <p className="text-xs text-blue-400">💡 {alerte.recommandation}</p>
                      </div>
                    )}
                    <p className="text-xs text-gray-600 mt-2">{formatDate(alerte.date)}</p>
                  </div>
                </div>
              </Card>
            ))}
          </div>
        ) : (
          <Card className="text-center py-10">
            <CheckCircle size={40} className="text-green-400 mx-auto mb-3" />
            <p className="text-gray-300 font-medium">Aucune alerte active</p>
            <p className="text-sm text-gray-500 mt-1">Le système surveille en continu les indicateurs</p>
          </Card>
        )}
      </div>

      {/* Recommandations */}
      {scoreRisque?.recommandations && (
        <Card>
          <CardTitle>🎯 Recommandations Stratégiques</CardTitle>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
            {scoreRisque.recommandations.map((rec, i) => (
              <div key={i} className="flex items-center gap-2 p-3 bg-oracle-accent/30 rounded-lg">
                <span className="text-sm text-gray-300">{rec}</span>
              </div>
            ))}
          </div>
        </Card>
      )}

      {/* Sentiment */}
      {sentiment && (
        <Card>
          <CardTitle>💬 Analyse de Sentiment Actuelle</CardTitle>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="text-center p-4 bg-oracle-accent/30 rounded-lg">
              <p className="text-xs text-gray-500 mb-1">Score Global</p>
              <p className={`text-2xl font-black ${
                sentiment.score_global < -0.3 ? 'text-red-400' :
                sentiment.score_global < 0 ? 'text-yellow-400' : 'text-green-400'
              }`}>{sentiment.score_global.toFixed(3)}</p>
            </div>
            <div className="p-4 bg-oracle-accent/30 rounded-lg">
              <p className="text-xs text-gray-500 mb-2">Mots-clés négatifs</p>
              <div className="flex flex-wrap gap-1">
                {sentiment.mots_cles_negatifs.map((mot: string, i: number) => (
                  <span key={i} className="px-2 py-0.5 bg-red-500/20 text-red-400 text-xs rounded-full border border-red-500/30">
                    {mot}
                  </span>
                ))}
              </div>
            </div>
            <div className="p-4 bg-oracle-accent/30 rounded-lg">
              <p className="text-xs text-gray-500 mb-2">Mots-clés positifs</p>
              <div className="flex flex-wrap gap-1">
                {sentiment.mots_cles_positifs.map((mot: string, i: number) => (
                  <span key={i} className="px-2 py-0.5 bg-green-500/20 text-green-400 text-xs rounded-full border border-green-500/30">
                    {mot}
                  </span>
                ))}
                {sentiment.mots_cles_positifs.length === 0 && (
                  <span className="text-xs text-gray-600">Aucun détecté</span>
                )}
              </div>
            </div>
          </div>
        </Card>
      )}
    </div>
  )
}
