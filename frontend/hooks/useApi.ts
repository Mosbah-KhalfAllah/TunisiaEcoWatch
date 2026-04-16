'use client'
import { useQuery } from '@tanstack/react-query'
import {
  fetchDashboard, fetchPredictions, fetchSentiment,
  fetchScoreRisque, fetchActualites, fetchAlertes,
  fetchTauxChange, fetchStats
} from '@/lib/api'

export const useDashboard = () =>
  useQuery({ queryKey: ['dashboard'], queryFn: fetchDashboard, refetchInterval: 5 * 60 * 1000 })

export const usePredictions = (type = 'taux_change', horizon = 90) =>
  useQuery({ queryKey: ['predictions', type, horizon], queryFn: () => fetchPredictions(type, horizon) })

export const useSentiment = () =>
  useQuery({ queryKey: ['sentiment'], queryFn: fetchSentiment })

export const useScoreRisque = () =>
  useQuery({ queryKey: ['score-risque'], queryFn: fetchScoreRisque })

export const useActualites = () =>
  useQuery({ queryKey: ['actualites'], queryFn: fetchActualites })

export const useAlertes = () =>
  useQuery({ queryKey: ['alertes'], queryFn: fetchAlertes })

export const useTauxChange = (jours = 30) =>
  useQuery({ queryKey: ['taux-change', jours], queryFn: () => fetchTauxChange(jours) })

export const useStats = (type: string, jours = 90) =>
  useQuery({ queryKey: ['stats', type, jours], queryFn: () => fetchStats(type, jours) })
