'use client'
import { Card, CardTitle } from '@/components/ui/Card'
import { getNiveauColor, getNiveauLabel } from '@/lib/utils'

interface ScoreRisqueCardProps {
  score: number
  niveau: string
  composantes?: { change: number; inflation: number; sentiment: number; tendances: number }
}

export function ScoreRisqueCard({ score, niveau, composantes }: ScoreRisqueCardProps) {
  const colors = getNiveauColor(niveau)

  const getBarColor = (val: number) => {
    if (val >= 75) return 'bg-red-500'
    if (val >= 55) return 'bg-orange-500'
    if (val >= 35) return 'bg-yellow-500'
    return 'bg-green-500'
  }

  return (
    <Card glow={niveau === 'critique' ? 'red' : niveau === 'alerte' ? 'yellow' : 'blue'} animated>
      <CardTitle>Niveau de Risque Économique</CardTitle>

      {/* Score principal */}
      <div className="flex items-center justify-between mb-4">
        <div>
          <div className={`text-5xl font-black ${colors.text}`}>{score.toFixed(0)}%</div>
          <div className={`text-sm font-semibold mt-1 ${colors.text}`}>{getNiveauLabel(niveau)}</div>
        </div>
        <div className={`w-20 h-20 rounded-full border-4 ${colors.border} flex items-center justify-center ${niveau === 'critique' ? 'pulse-ring' : ''}`}>
          <span className="text-3xl">
            {niveau === 'critique' ? '🚨' : niveau === 'alerte' ? '⚠️' : niveau === 'attention' ? '👁️' : '✅'}
          </span>
        </div>
      </div>

      {/* Barre de progression */}
      <div className="w-full bg-oracle-accent rounded-full h-3 mb-4">
        <div
          className={`h-3 rounded-full transition-all duration-1000 ${getBarColor(score)}`}
          style={{ width: `${Math.min(score, 100)}%` }}
        />
      </div>

      {/* Composantes */}
      {composantes && (
        <div className="space-y-2 mt-4">
          <p className="text-xs text-gray-500 uppercase tracking-wider">Composantes</p>
          {Object.entries(composantes).map(([key, val]) => {
            const labels: Record<string, string> = {
              change: '💱 Taux de change',
              inflation: '📈 Inflation',
              sentiment: '💬 Sentiment social',
              tendances: '🔍 Tendances recherche',
            }
            return (
              <div key={key} className="flex items-center gap-2">
                <span className="text-xs text-gray-400 w-36">{labels[key] || key}</span>
                <div className="flex-1 bg-oracle-accent rounded-full h-1.5">
                  <div
                    className={`h-1.5 rounded-full ${getBarColor(val)}`}
                    style={{ width: `${Math.min(val, 100)}%` }}
                  />
                </div>
                <span className="text-xs text-gray-400 w-8 text-right">{val.toFixed(0)}%</span>
              </div>
            )
          })}
        </div>
      )}
    </Card>
  )
}
