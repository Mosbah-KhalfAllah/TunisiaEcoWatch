'use client'
import { RefreshCw, Flag } from 'lucide-react'
import { useState, useEffect } from 'react'
import { declencherCollecte } from '@/lib/api'
import { useQueryClient } from '@tanstack/react-query'

export function TopBar() {
  const [loading, setLoading] = useState(false)
  const [heure, setHeure] = useState('')
  const queryClient = useQueryClient()

  useEffect(() => {
    const maj = () => setHeure(new Date().toLocaleTimeString('fr-FR'))
    maj()
    const interval = setInterval(maj, 1000)
    return () => clearInterval(interval)
  }, [])

  const handleRefresh = async () => {
    setLoading(true)
    try {
      await declencherCollecte()
      await queryClient.invalidateQueries()
    } catch (e) {
      // silencieux si backend non disponible
    } finally {
      setLoading(false)
    }
  }

  return (
    <header className="h-16 bg-oracle-card border-b border-oracle-border flex items-center justify-between px-6">
      <div className="flex items-center gap-3">
        <Flag size={16} className="text-red-400" />
        <span className="text-sm text-gray-300">
          Système de surveillance économique — <span className="text-cyan-400 font-semibold">Tunisie 🇹🇳</span>
        </span>
      </div>

      <div className="flex items-center gap-4">
        {heure && (
          <div className="text-xs text-gray-500">
            Mise à jour: {heure}
          </div>
        )}
        <button
          onClick={handleRefresh}
          disabled={loading}
          className="flex items-center gap-2 px-4 py-2 bg-blue-500/20 hover:bg-blue-500/30 border border-blue-500/30 rounded-lg text-blue-400 text-sm font-medium transition-all disabled:opacity-50"
        >
          <RefreshCw size={14} className={loading ? 'animate-spin' : ''} />
          {loading ? 'Collecte...' : 'Actualiser'}
        </button>
      </div>
    </header>
  )
}
