import { useEffect, useState } from 'react'
import websocketService from '../services/websocket'

export const useWebSocket = (url) => {
  const [isConnected, setIsConnected] = useState(false)
  const [lastMessage, setLastMessage] = useState(null)

  useEffect(() => {
    websocketService.on('connected', () => setIsConnected(true))
    websocketService.on('disconnected', () => setIsConnected(false))
    websocketService.on('message', (data) => setLastMessage(data))
    
    websocketService.connect(url)
    
    return () => {
      websocketService.disconnect()
    }
  }, [url])

  return { isConnected, lastMessage, sendMessage: websocketService.send }
}