import { useState, useEffect } from 'react'
import api from '../services/api'

export const useIncidents = (limit = 10) => {
  const [incidents, setIncidents] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchIncidents = async () => {
    try {
      const response = await api.get(`/dashboard/incidents/recent?limit=${limit}`)
      setIncidents(response.data.incidents)
    } catch (error) {
      console.error('Error fetching incidents:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchIncidents()
    const interval = setInterval(fetchIncidents, 10000)
    return () => clearInterval(interval)
  }, [limit])

  return { incidents, loading, refetch: fetchIncidents }
}