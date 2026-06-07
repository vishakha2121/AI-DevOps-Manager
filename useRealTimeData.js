import { useState, useEffect } from 'react'

export const useRealTimeData = (initialData = []) => {
  const [data, setData] = useState(initialData)

  useEffect(() => {
    const interval = setInterval(() => {
      const newPoint = {
        time: new Date().toLocaleTimeString(),
        value: Math.random() * 100
      }
      setData(prev => [...prev.slice(-20), newPoint])
    }, 2000)

    return () => clearInterval(interval)
  }, [])

  return data
}