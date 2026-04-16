'use client'
import {
  AreaChart, Area, XAxis, YAxis, CartesianGrid,
  Tooltip, ResponsiveContainer, ReferenceLine
} from 'recharts'
import { Card, CardTitle } from '@/components/ui/Card'
import { format } from 'date-fns'
import { fr } from 'date-fns/locale'

interface TauxChangeChartProps {
  historique: Array<{ date: string; valeur: number }>
  predictions?: Array<{ date: string; valeur: number; bas?: number; haut?: number }>
  titre?: string
}

const CustomTooltip = ({ active, payload, label }: any) => {
  if (!active || !payload?.length) return null
  return (
    <div className="bg-oracle-card border border-oracle-border rounded-lg p-3 shadow-xl">
      <p className="text-xs text-gray-400 mb-1">{label}</p>
      {payload.map((p: any, i: number) => (
        <p key={i} className="text-sm font-semibold" style={{ color: p.color }}>
          {p.name}: {p.value?.toFixed(4)} TND
        </p>
      ))}
    </div>
  )
}

export function TauxChangeChart({ historique, predictions = [], titre = "USD / Dinar Tunisien" }: TauxChangeChartProps) {
  const formatDate = (d: string) => {
    try { return format(new Date(d), 'dd MMM', { locale: fr }) }
    catch { return d }
  }

  // Fusionner historique + prédictions
  const dataHistorique = historique.map(d => ({
    date: formatDate(d.date),
    reel: d.valeur,
    predit: undefined as number | undefined,
    bas: undefined as number | undefined,
    haut: undefined as number | undefined,
  }))

  const dataPredictions = predictions.slice(0, 12).map(d => ({
    date: formatDate(d.date),
    reel: undefined as number | undefined,
    predit: d.valeur,
    bas: d.bas,
    haut: d.haut,
  }))

  const allData = [...dataHistorique.slice(-30), ...dataPredictions]
  const dernierReel = historique[historique.length - 1]?.valeur || 3.12

  return (
    <Card className="col-span-2">
      <div className="flex items-center justify-between mb-4">
        <CardTitle>{titre}</CardTitle>
        <div className="flex items-center gap-4 text-xs">
          <span className="flex items-center gap-1.5">
            <span className="w-3 h-0.5 bg-cyan-400 inline-block" />
            <span className="text-gray-400">Historique</span>
          </span>
          <span className="flex items-center gap-1.5">
            <span className="w-3 h-0.5 bg-purple-400 inline-block border-dashed border-t border-purple-400" />
            <span className="text-gray-400">Prédiction IA</span>
          </span>
        </div>
      </div>

      <ResponsiveContainer width="100%" height={260}>
        <AreaChart data={allData} margin={{ top: 5, right: 10, left: 0, bottom: 5 }}>
          <defs>
            <linearGradient id="gradReel" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#06b6d4" stopOpacity={0.3} />
              <stop offset="95%" stopColor="#06b6d4" stopOpacity={0} />
            </linearGradient>
            <linearGradient id="gradPredit" x1="0" y1="0" x2="0" y2="1">
              <stop offset="5%" stopColor="#8b5cf6" stopOpacity={0.3} />
              <stop offset="95%" stopColor="#8b5cf6" stopOpacity={0} />
            </linearGradient>
          </defs>
          <CartesianGrid strokeDasharray="3 3" stroke="#1a2744" />
          <XAxis dataKey="date" tick={{ fill: '#6b7280', fontSize: 11 }} tickLine={false} axisLine={false} />
          <YAxis tick={{ fill: '#6b7280', fontSize: 11 }} tickLine={false} axisLine={false} domain={['auto', 'auto']} />
          <Tooltip content={<CustomTooltip />} />
          <ReferenceLine y={dernierReel} stroke="#374151" strokeDasharray="3 3" />
          <Area type="monotone" dataKey="reel" name="Réel" stroke="#06b6d4" strokeWidth={2} fill="url(#gradReel)" connectNulls={false} dot={false} />
          <Area type="monotone" dataKey="predit" name="Prédit" stroke="#8b5cf6" strokeWidth={2} strokeDasharray="5 5" fill="url(#gradPredit)" connectNulls={false} dot={false} />
        </AreaChart>
      </ResponsiveContainer>
    </Card>
  )
}
