import axios from 'axios'

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_URL,
  timeout: 15000,
  headers: { 'Content-Type': 'application/json' },
})

// ─── Types ────────────────────────────────────────────────────────────────────

export interface DashboardData {
  taux_change: { valeur: number; variation: number; date: string }
  score_risque: { score: number; niveau: 'normal' | 'attention' | 'alerte' | 'critique' }
  predictions_taux: Array<{ date: string; valeur: number; bas: number; haut: number }>
  sentiment: { score: number; niveau: string; mots_negatifs: string[] }
  historique_taux: Array<{ date: string; valeur: number }>
  indicateurs: { inflation: number; chomage: number; taux_directeur_bct: number }
  actualites: Array<{ titre: string; source: string; sentiment: string; date: string }>
  tendances_recherche: Record<string, number>
  derniere_mise_a_jour: string
}

export interface Prediction {
  date: string
  valeur: number
  intervalle_bas: number
  intervalle_haut: number
  bas?: number
  haut?: number
  confiance?: number
}

export interface SentimentData {
  date: string
  score_global: number
  score_news: number
  score_tendances: number
  niveau_alerte: string
  mots_cles_negatifs: string[]
  mots_cles_positifs: string[]
}

export interface ScoreRisque {
  date: string
  score_risque: number
  niveau: string
  composantes: { change: number; inflation: number; sentiment: number; tendances: number }
  alertes_correlations: Array<{ type: string; message: string; niveau: string; probabilite: number }>
  recommandations: string[]
}

// ─── API Functions ─────────────────────────────────────────────────────────────

export const fetchDashboard = async (): Promise<DashboardData> => {
  const { data } = await api.get('/api/dashboard/')
  return data
}

export const fetchPredictions = async (type = 'taux_change', horizon = 90): Promise<Prediction[]> => {
  const { data } = await api.get('/api/ai/predictions/', { params: { type, horizon } })
  return data
}

export const fetchSentiment = async (): Promise<SentimentData> => {
  const { data } = await api.get('/api/ai/sentiment/')
  return data
}

export const fetchScoreRisque = async (): Promise<ScoreRisque> => {
  const { data } = await api.get('/api/ai/score-risque/')
  return data
}

export const fetchActualites = async () => {
  const { data } = await api.get('/api/economic/actualites/')
  return data
}

export const fetchTauxChange = async (jours = 30) => {
  const { data } = await api.get('/api/economic/taux-change/', { params: { jours } })
  return data
}

export const fetchIndicateurs = async (indicateur?: string) => {
  const { data } = await api.get('/api/economic/indicateurs/', {
    params: indicateur ? { indicateur } : {}
  })
  return data
}

export const fetchTendances = async () => {
  const { data } = await api.get('/api/economic/tendances/')
  return data
}

export const fetchAlertes = async () => {
  const { data } = await api.get('/api/ai/alertes/')
  return data
}

export const declencherCollecte = async () => {
  const { data } = await api.post('/api/economic/collecter/')
  return data
}

export const fetchStats = async (type: string, jours = 90) => {
  const { data } = await api.get('/api/dashboard/stats/', { params: { type, jours } })
  return data
}

export default api
