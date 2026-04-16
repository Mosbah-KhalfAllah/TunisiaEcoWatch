'use client'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts'
import { Card, CardTitle } from '@/components/ui/Card'
import { format } from 'date-fns'
import { fr } from 'date-fns/locale'

interface SentimentChartProps {
  data: Array<{ date: string; valeur: number; niveau?: string }>
  titre?: string
}

export function SentimentChart({ data, titre = "Évolution du Sentiment Économique" }: SentimentChartProps) {
  const formatted = data.map(d => ({
    ...d,
    date: (() => { try { return format(new Date(d.date), 'dd MMM', { locale: fr }) } catch { return d.date } })(),
  }))

  const getColor = (val: number) => val < -0.3 ? '#ef4444' : val < 0 ? '#f59e0b' : '#10b981'

  return (
    <Card>
      <CardTitle>{titre}</CardTitle>
      <ResponsiveContainer width="100%" height={200}>
        <LineChart data={formatted}>
          <CartesianGrid strokeDasharray="3 3" stroke="#1a2744" />
          <XAxis dataKey="date" tick={{ fill: '#6b7280', fontSize: 10 }} tickLine={false} axisLine={false} />
          <YAxis domain={[-1, 1]} tick={{ fill: '#6b7280', fontSize: 10 }} tickLine={false} axisLine={false} />
          <Tooltip
            contentStyle={{ background: '#0d1526', border: '1px solid #1a2744', borderRadius: '8px' }}
            formatter={(val: number) => [val.toFixed(3), 'Score sentiment']}
          />
          <ReferenceLine y={0} stroke="#374151" strokeDasharray="3 3" />
          <ReferenceLine y={-0.3} stroke="#f59e0b" strokeDasharray="2 2" strokeOpacity={0.5} />
          <ReferenceLine y={-0.6} stroke="#ef4444" strokeDasharray="2 2" strokeOpacity={0.5} />
          <Line
            type="monotone"
            dataKey="valeur"
            stroke="#3b82f6"
            strokeWidth={2}
            dot={false}
            activeDot={{ r: 4, fill: '#3b82f6' }}
          />
        </LineChart>
      </ResponsiveContainer>
      <div className="flex gap-4 mt-2 text-xs text-gray-500">
        <span className="flex items-center gap-1"><span className="w-2 h-0.5 bg-green-400 inline-block" /> Positif (&gt;0)</span>
        <span className="flex items-center gap-1"><span className="w-2 h-0.5 bg-yellow-400 inline-block" /> Attention (&lt;-0.3)</span>
        <span className="flex items-center gap-1"><span className="w-2 h-0.5 bg-red-400 inline-block" /> Critique (&lt;-0.6)</span>
      </div>
    </Card>
  )
}
