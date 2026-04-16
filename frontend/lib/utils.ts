export function getNiveauColor(niveau: string) {
  switch (niveau) {
    case 'critique': return { text: 'text-red-400', bg: 'bg-red-500/20', border: 'border-red-500/50', hex: '#ef4444' }
    case 'alerte':   return { text: 'text-orange-400', bg: 'bg-orange-500/20', border: 'border-orange-500/50', hex: '#f97316' }
    case 'attention':return { text: 'text-yellow-400', bg: 'bg-yellow-500/20', border: 'border-yellow-500/50', hex: '#f59e0b' }
    default:         return { text: 'text-green-400', bg: 'bg-green-500/20', border: 'border-green-500/50', hex: '#10b981' }
  }
}

export function getNiveauLabel(niveau: string) {
  switch (niveau) {
    case 'critique': return '🔴 Critique'
    case 'alerte':   return '🟠 Alerte'
    case 'attention':return '🟡 Attention'
    default:         return '🟢 Normal'
  }
}

export function formatDate(dateStr: string) {
  return new Date(dateStr).toLocaleDateString('fr-FR', {
    day: '2-digit', month: 'short', year: 'numeric'
  })
}

export function formatNumber(n: number, decimals = 2) {
  return n.toFixed(decimals)
}

export function getVariationColor(variation: number) {
  if (variation > 0) return 'text-red-400'
  if (variation < 0) return 'text-green-400'
  return 'text-gray-400'
}

export function getVariationIcon(variation: number) {
  if (variation > 0) return '↑'
  if (variation < 0) return '↓'
  return '→'
}
