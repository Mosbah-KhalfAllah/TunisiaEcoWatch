'use client'
import { RadarChart, Radar, PolarGrid, PolarAngleAxis, ResponsiveContainer, Tooltip } from 'recharts'
import { Card, CardTitle } from '@/components/ui/Card'

interface RadarRisqueProps {
  composantes: { change: number; inflation: number; sentiment: number; tendances: number }
}

export function RadarRisque({ composantes }: RadarRisqueProps) {
  const data = [
    { sujet: 'Taux de change', valeur: composantes.change },
    { sujet: 'Inflation', valeur: composantes.inflation },
    { sujet: 'Sentiment', valeur: composantes.sentiment },
    { sujet: 'Tendances', valeur: composantes.tendances },
  ]

  return (
    <Card>
      <CardTitle>Radar des Risques</CardTitle>
      <ResponsiveContainer width="100%" height={220}>
        <RadarChart data={data}>
          <PolarGrid stroke="#1a2744" />
          <PolarAngleAxis dataKey="sujet" tick={{ fill: '#9ca3af', fontSize: 11 }} />
          <Radar
            name="Risque"
            dataKey="valeur"
            stroke="#3b82f6"
            fill="#3b82f6"
            fillOpacity={0.25}
            strokeWidth={2}
          />
          <Tooltip
            contentStyle={{ background: '#0d1526', border: '1px solid #1a2744', borderRadius: '8px' }}
            labelStyle={{ color: '#9ca3af' }}
            itemStyle={{ color: '#3b82f6' }}
          />
        </RadarChart>
      </ResponsiveContainer>
    </Card>
  )
}
