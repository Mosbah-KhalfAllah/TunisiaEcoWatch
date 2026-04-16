'use client'
import { useActualites } from '@/hooks/useApi'
import { Card, CardTitle } from '@/components/ui/Card'
import { CardSkeleton } from '@/components/ui/Skeleton'
import { formatDate } from '@/lib/utils'
import { ExternalLink } from 'lucide-react'

export default function ActualitesPage() {
  const { data: actualites, isLoading } = useActualites()

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-black gradient-text">Actualités Économiques</h1>
        <p className="text-sm text-gray-400 mt-1">Analyse de sentiment automatique par IA</p>
      </div>

      {isLoading ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {[...Array(6)].map((_, i) => <CardSkeleton key={i} />)}
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          {(actualites || []).map((actu: any, i: number) => (
            <Card key={i} className={`border ${
              actu.sentiment === 'negatif' ? 'border-red-500/20' :
              actu.sentiment === 'positif' ? 'border-green-500/20' : 'border-oracle-border'
            }`}>
              <div className="flex items-start justify-between gap-3">
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-2">
                    <span className={`w-2 h-2 rounded-full flex-shrink-0 ${
                      actu.sentiment === 'negatif' ? 'bg-red-400' :
                      actu.sentiment === 'positif' ? 'bg-green-400' : 'bg-gray-400'
                    }`} />
                    <span className="text-xs text-gray-500">{actu.source}</span>
                    <span className="text-xs text-gray-600">·</span>
                    <span className="text-xs text-gray-500">{formatDate(actu.date_publication || actu.date)}</span>
                  </div>
                  <h3 className="text-sm font-medium text-gray-200 leading-snug">{actu.titre}</h3>
                  {actu.description && (
                    <p className="text-xs text-gray-500 mt-2 line-clamp-2">{actu.description}</p>
                  )}
                </div>
                {actu.url && actu.url !== '#' && (
                  <a href={actu.url} target="_blank" rel="noopener noreferrer"
                    className="text-gray-600 hover:text-blue-400 transition-colors flex-shrink-0">
                    <ExternalLink size={14} />
                  </a>
                )}
              </div>
              <div className="mt-3 flex items-center gap-2">
                <span className={`px-2 py-0.5 rounded-full text-xs font-medium border ${
                  actu.sentiment === 'negatif' ? 'bg-red-500/20 text-red-400 border-red-500/30' :
                  actu.sentiment === 'positif' ? 'bg-green-500/20 text-green-400 border-green-500/30' :
                  'bg-gray-500/20 text-gray-400 border-gray-500/30'
                }`}>
                  {actu.sentiment === 'negatif' ? '😟 Négatif' :
                   actu.sentiment === 'positif' ? '😊 Positif' : '😐 Neutre'}
                </span>
                {actu.score_impact !== undefined && actu.score_impact !== 0 && (
                  <span className="text-xs text-gray-500">Impact: {actu.score_impact.toFixed(2)}</span>
                )}
              </div>
            </Card>
          ))}
          {(!actualites || actualites.length === 0) && (
            <div className="col-span-2">
              <Card className="text-center py-12">
                <p className="text-4xl mb-3">📰</p>
                <p className="text-gray-400 font-medium">Aucune actualité disponible</p>
                <p className="text-sm text-gray-600 mt-2">
                  Ajoutez votre clé <code className="text-blue-400">NEWS_API_KEY</code> dans le fichier <code className="text-blue-400">.env</code>
                </p>
              </Card>
            </div>
          )}
        </div>
      )}
    </div>
  )
}
