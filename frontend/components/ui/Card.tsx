import { clsx } from 'clsx'

interface CardProps {
  children: React.ReactNode
  className?: string
  glow?: 'blue' | 'red' | 'green' | 'yellow' | 'none'
  animated?: boolean
}

export function Card({ children, className, glow = 'none', animated = false }: CardProps) {
  const glowClass = {
    blue: 'glow-blue',
    red: 'glow-red',
    green: 'glow-green',
    yellow: 'glow-yellow',
    none: '',
  }[glow]

  return (
    <div className={clsx(
      'glass-card rounded-xl p-5',
      glowClass,
      animated && 'border-animated',
      className
    )}>
      {children}
    </div>
  )
}

export function CardTitle({ children, className }: { children: React.ReactNode; className?: string }) {
  return (
    <h3 className={clsx('text-sm font-semibold text-gray-400 uppercase tracking-wider mb-3', className)}>
      {children}
    </h3>
  )
}
