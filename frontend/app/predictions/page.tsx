'use client'
import { useState } from 'react'
import { usePredictions } from '@/hooks/useApi'
import { TauxChangeChart } from '@/components/charts/TauxChangeChart'
import { Card, CardTitle } from '@/components/ui/Card'
import { CardSkeleton } from '@/components/ui/Skeleton'
import { formatDate } from '@/lib/utils'

const TYPES = [
  { value: 'taux_change', label: '💱 Taux de Change USD/TND', unite: 'TND' },
  { value: 'inflation',   label: '📈 Inflation',              unite: '%' },
  { value: 'chomage',     label: '👥 Chômage',                unite: '%' },
]

const HORIZONS = [
  { value: 30,  label: '1 mois' },
  { value: 90,  label: '3 mois' },
  { value: 180, label: '6 mois' },
  { value: 365, label: '1 an' },
]

export default function PredictionsPage() {
  const [type, setType] = useState('taux_change')
  const [horizon, setHorizon] = useState(90)
  const { data: predictions, isLoading } = usePredictions(type, horizon)

  const typeInfo = TYPES.find(t => t.value === type)!

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-black gradient-text">Prédictions IA</h1>
        <p className="text-sm text-gray-400 mt-1">Modèle Prophet (Meta) — Séries temporelles</p>
      </div>

      {/* Filtres */}
      <Card>
        <div className="flex flex-wrap gap-6">
          <div>
            <p className="text-xs text-gray-500 uppercase tracking-wider mb-2">Indicateur</p>
            <div className="flex gap-2">
              {TYPES.map(t => (
                <button
                  key={t.value}
                  onClick={() => setType(t.value)}
                  className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-all ${
                    type === t.value
                      ? 'bg-blue-500/30 text-blue-400 border border-blue-500/50'
                      : 'bg-oracle-accent/30 text-gray-400 hover:text-white border border-transparent'
                  }`}
                >
                  {t.label}
                </button>
              ))}
            </div>
          </div>
          <div>
            <p className="text-xs text-gray-500 uppercase tracking-wider mb-2">Horizon</p>
            <div className="flex gap-2">
              {HORIZONS.map(h => (
                <button
                  key={h.value}
                  onClick={() => setHorizon(h.value)}
                  className={`px-3 py-1.5 rounded-lg text-sm font-medium transition-all ${
                    horizon === h.value
                      ? 'bg-purple-500/30 text-purple-400 border border-purple-500/50'
                      : 'bg-oracle-accent/30 text-gray-400 hover:text-white border border-transparent'
                  }`}
                >
                  {h.label}
                </button>
              ))}
            </div>
          </div>
        </div>
      </Card>

      {isLoading ? (
        <div className="grid grid-cols-1 gap-4">
          <ChartSkeleton />
          <div className="grid grid-cols-3 gap-4">
            {[...Array(3)].map((_, i) => <CardSkeleton key={i} />)}
          </div>
        </div>
      ) : (
        <>
          {/* Graphique prédictions */}
          <div className="grid grid-cols-1">
            <TauxChangeChart
              historique={[]}
              predictions={predictions || []}
              titre={`Prédiction — ${typeInfo.label}`}
            />
          </div>

          {/* Tableau des prédictions */}
          <Card>
            <CardTitle>📊 Détail des Prédictions</CardTitle>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-oracle-border">
                    <th className="text-left py-2 px-3 text-gray-400 font-medium">Date</th>
                    <th className="text-right py-2 px-3 text-gray-400 font-medium">Valeur Prédite</th>
                    <th className="text-right py-2 px-3 text-gray-400 font-medium">Intervalle Bas</th>
                    <th className="text-right py-2 px-3 text-gray-400 font-medium">Intervalle Haut</th>
                    <th className="text-right py-2 px-3 text-gray-400 font-medium">Variation</th>
                  </tr>
                </thead>
                <tbody>
                  {(predictions || []).slice(0, 12).map((pred, i) => {
                    const prev = predictions?.[i - 1]
                    const variation = prev ? ((pred.valeur - prev.valeur) / prev.valeur * 100) : 0
                    return (
                      <tr key={i} className="border-b border-oracle-border/50 hover:bg-oracle-accent/20 transition-colors">
                        <td className="py-2 px-3 text-gray-300">{formatDate(pred.date)}</td>
                        <td className="py-2 px-3 text-right font-semibold text-blue-400">
                          {pred.valeur?.toFixed(4)} {typeInfo.unite}
                        </td>
                        <td className="py-2 px-3 text-right text-gray-500">{pred.intervalle_bas?.toFixed(4)}</td>
                        <td className="py-2 px-3 text-right text-gray-500">{pred.intervalle_haut?.toFixed(4)}</td>
                        <td className={`py-2 px-3 text-right font-medium ${variation > 0 ? 'text-red-400' : variation < 0 ? 'text-green-400' : 'text-gray-400'}`}>
                          {variation !== 0 ? `${variation > 0 ? '+' : ''}${variation.toFixed(2)}%` : '—'}
                        </td>
                      </tr>
                    )
                  })}
                </tbody>
              </table>
            </div>
          </Card>

          {/* Info modèle */}
          <Card className="border border-blue-500/20 bg-blue-500/5">
            <div className="flex items-start gap-3">
              <span className="text-2xl">🧠</span>
              <div>
                <p className="text-sm font-semibold text-blue-400">Modèle Prophet (Meta AI)</p>
                <p className="text-xs text-gray-400 mt-1">
                  Algorithme de prédiction de séries temporelles développé par Meta. 
                  Prend en compte la saisonnalité, les tendances et les événements exceptionnels.
                  Intervalle de confiance à 80%.
                </p>
              </div>
            </div>
          </Card>
        </>
      )}
    </div>
  )
}

function ChartSkeleton() {
  return (
    <div className="glass-card rounded-xl p-5">
      <div className="animate-pulse bg-oracle-accent/30 rounded h-4 w-1/4 mb-4" />
      <div className="animate-pulse bg-oracle-accent/30 rounded h-64 w-full" />
    </div>
  )
}
