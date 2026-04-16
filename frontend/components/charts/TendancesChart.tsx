'use client'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts'
import { Card, CardTitle } from '@/components/ui/Card'

interface TendancesChartProps {
  tendances: Record<string, number>
}

export function TendancesChart({ tendances }: TendancesChartProps) {
  const data = Object.entries(tendances)
    .map(([mot, score]) => ({ mot: mot.replace(' tunisie', ''), score }))
    .sort((a, b) => b.score - a.score)
    .slice(0, 6)

  const getColor = (score: number) => {
    if (score >= 70) return '#ef4444'
    if (score >= 50) return '#f97316'
    if (score >= 30) return '#f59e0b'
    return '#10b981'
  }

  return (
    <Card>
      <CardTitle>🔍 Tendances de Recherche Google</CardTitle>
      <ResponsiveContainer width="100%" height={200}>
        <BarChart data={data} layout="vertical" margin={{ left: 10, right: 20 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#1a2744" horizontal={false} />
          <XAxis type="number" domain={[0, 100]} tick={{ fill: '#6b7280', fontSize: 10 }} tickLine={false} axisLine={false} />
          <YAxis type="category" dataKey="mot" tick={{ fill: '#9ca3af', fontSize: 11 }} tickLine={false} axisLine={false} width={90} />
          <Tooltip
            contentStyle={{ background: '#0d1526', border: '1px solid #1a2744', borderRadius: '8px' }}
            labelStyle={{ color: '#9ca3af' }}
            formatter={(val: number) => [`${val}/100`, 'Score']}
          />
          <Bar dataKey="score" radius={[0, 4, 4, 0]}>
            {data.map((entry, i) => (
              <Cell key={i} fill={getColor(entry.score)} />
            ))}
          </Bar>
        </BarChart>
      </ResponsiveContainer>
    </Card>
  )
}
