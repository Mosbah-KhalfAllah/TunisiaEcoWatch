'use client'
import { Card, CardTitle } from '@/components/ui/Card'
import { getVariationColor, getVariationIcon } from '@/lib/utils'
import { TrendingUp, TrendingDown, Minus } from 'lucide-react'

interface KPICardProps {
  titre: string
  valeur: number | string
  unite?: string
  variation?: number
  icon?: string
  description?: string
  couleur?: 'blue' | 'green' | 'red' | 'yellow' | 'purple'
}

const COULEURS = {
  blue:   { text: 'text-blue-400',   bg: 'bg-blue-500/10',   border: 'border-blue-500/20' },
  green:  { text: 'text-green-400',  bg: 'bg-green-500/10',  border: 'border-green-500/20' },
  red:    { text: 'text-red-400',    bg: 'bg-red-500/10',    border: 'border-red-500/20' },
  yellow: { text: 'text-yellow-400', bg: 'bg-yellow-500/10', border: 'border-yellow-500/20' },
  purple: { text: 'text-purple-400', bg: 'bg-purple-500/10', border: 'border-purple-500/20' },
}

export function KPICard({ titre, valeur, unite, variation, icon, description, couleur = 'blue' }: KPICardProps) {
  const c = COULEURS[couleur]

  return (
    <Card className={`border ${c.border} ${c.bg}`}>
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <CardTitle>{titre}</CardTitle>
          <div className="flex items-baseline gap-2">
            <span className={`text-3xl font-black ${c.text}`}>{valeur}</span>
            {unite && <span className="text-sm text-gray-400">{unite}</span>}
          </div>
          {description && <p className="text-xs text-gray-500 mt-1">{description}</p>}
        </div>
        {icon && (
          <div className={`text-3xl p-2 rounded-lg ${c.bg}`}>{icon}</div>
        )}
      </div>

      {variation !== undefined && (
        <div className={`flex items-center gap-1 mt-3 text-sm font-medium ${getVariationColor(variation)}`}>
          {variation > 0 ? <TrendingUp size={14} /> : variation < 0 ? <TrendingDown size={14} /> : <Minus size={14} />}
          <span>{variation > 0 ? '+' : ''}{variation.toFixed(2)}%</span>
          <span className="text-gray-500 font-normal text-xs">vs hier</span>
        </div>
      )}
    </Card>
  )
}
