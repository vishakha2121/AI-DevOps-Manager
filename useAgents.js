import { useState, useEffect } from 'react'
import { agentService } from '../services/agentService'

export const useAgents = () => {
  const [agents, setAgents] = useState([])
  const [loading, setLoading] = useState(true)

  const fetchAgents = async () => {
    try {
      const data = await agentService.getAgentStatus()
      setAgents(data)
    } catch (error) {
      console.error('Error fetching agents:', error)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchAgents()
    const interval = setInterval(fetchAgents, 5000)
    return () => clearInterval(interval)
  }, [])

  return { agents, loading, refetch: fetchAgents }
}