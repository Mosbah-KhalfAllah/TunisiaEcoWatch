'use client'
import Link from 'next/link'
import { usePathname } from 'next/navigation'
import { clsx } from 'clsx'
import {
  LayoutDashboard, TrendingUp, Newspaper,
  Bell, BarChart3, Brain, Activity
} from 'lucide-react'

const NAV_ITEMS = [
  { href: '/dashboard',    label: 'Tableau de bord', icon: LayoutDashboard },
  { href: '/predictions',  label: 'Prédictions IA',  icon: Brain },
  { href: '/actualites',   label: 'Actualités',       icon: Newspaper },
  { href: '/alertes',      label: 'Alertes',          icon: Bell },
]

export function Sidebar() {
  const pathname = usePathname()

  return (
    <aside className="w-64 bg-oracle-card border-r border-oracle-border flex flex-col">
      {/* Logo */}
      <div className="p-6 border-b border-oracle-border">
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-blue-500 to-cyan-500 flex items-center justify-center text-xl">
            🔮
          </div>
          <div>
            <h1 className="font-bold text-white text-sm leading-tight">AI Economic</h1>
            <p className="text-xs text-cyan-400 font-semibold">Oracle — Tunisie</p>
          </div>
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-4 space-y-1">
        <p className="text-xs text-gray-500 uppercase tracking-wider px-3 mb-3">Navigation</p>
        {NAV_ITEMS.map(({ href, label, icon: Icon }) => {
          const active = pathname === href || pathname.startsWith(href + '/')
          return (
            <Link
              key={href}
              href={href}
              className={clsx(
                'flex items-center gap-3 px-3 py-2.5 rounded-lg text-sm font-medium transition-all',
                active
                  ? 'bg-blue-500/20 text-blue-400 border border-blue-500/30'
                  : 'text-gray-400 hover:text-white hover:bg-oracle-accent/50'
              )}
            >
              <Icon size={18} />
              {label}
            </Link>
          )
        })}
      </nav>

      {/* Footer */}
      <div className="p-4 border-t border-oracle-border">
        <div className="flex items-center gap-2 px-3 py-2">
          <div className="w-2 h-2 rounded-full bg-green-400 animate-pulse" />
          <span className="text-xs text-gray-400">Système actif</span>
        </div>
        <p className="text-xs text-gray-600 px-3 mt-1">v1.0.0 — Hackathon 2024</p>
      </div>
    </aside>
  )
}
