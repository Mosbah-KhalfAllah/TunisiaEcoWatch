import { clsx } from 'clsx'

interface BadgeProps {
  niveau: 'normal' | 'attention' | 'alerte' | 'critique' | string
  size?: 'sm' | 'md'
}

const CONFIG = {
  critique: { label: '🔴 Critique', classes: 'bg-red-500/20 text-red-400 border-red-500/50' },
  alerte:   { label: '🟠 Alerte',   classes: 'bg-orange-500/20 text-orange-400 border-orange-500/50' },
  attention:{ label: '🟡 Attention',classes: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/50' },
  normal:   { label: '🟢 Normal',   classes: 'bg-green-500/20 text-green-400 border-green-500/50' },
}

export function NiveauBadge({ niveau, size = 'md' }: BadgeProps) {
  const config = CONFIG[niveau as keyof typeof CONFIG] || CONFIG.normal
  return (
    <span className={clsx(
      'inline-flex items-center border rounded-full font-semibold',
      config.classes,
      size === 'sm' ? 'px-2 py-0.5 text-xs' : 'px-3 py-1 text-sm'
    )}>
      {config.label}
    </span>
  )
}

export function SentimentBadge({ score }: { score: number }) {
  const niveau = score < -0.5 ? 'critique' : score < -0.2 ? 'alerte' : score < 0 ? 'attention' : 'normal'
  const label = score < -0.5 ? '😰 Très négatif' : score < -0.2 ? '😟 Négatif' : score < 0 ? '😐 Légèrement négatif' : '😊 Positif'
  const config = CONFIG[niveau]
  return (
    <span className={clsx('inline-flex items-center border rounded-full px-3 py-1 text-sm font-semibold', config.classes)}>
      {label}
    </span>
  )
}
