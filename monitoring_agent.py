from app.agents.base_agent import BaseAgent
from app.services.log_simulator import LogSimulator
from app.services.k8s_simulator import K8sSimulator
from typing import Dict, Any
import logging
from datetime import datetime
import uuid

logger = logging.getLogger(__name__)

class MonitoringAgent(BaseAgent):
    def __init__(self):
        super().__init__("MonitoringAgent")
        self.log_simulator = LogSimulator()
        self.k8s_simulator = K8sSimulator()
        self.detected_anomalies = []
        
    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Monitor logs and detect anomalies"""
        self.update_status("SCANNING")
        
        try:
            # Get logs from simulator
            logs = await self.log_simulator.fetch_logs(context.get("timeframe", "last_5m"))
            
            # Get K8s events
            k8s_events = await self.k8s_simulator.get_events()
            
            # Analyze for anomalies
            anomalies = await self.analyze_logs(logs, k8s_events)
            
            if anomalies:
                await self.log_action("ANOMALY_DETECTED", {"count": len(anomalies), "anomalies": anomalies})
                self.detected_anomalies.extend(anomalies)
                
                # Create incident for first anomaly
                incident = await self.create_incident(anomalies[0])
                
                self.update_status("ANOMALY_FOUND")
                return {
                    "status": "anomaly_detected",
                    "anomalies": anomalies,
                    "incident": incident,
                    "timestamp": datetime.utcnow().isoformat()
                }
            
            self.update_status("HEALTHY")
            return {
                "status": "healthy",
                "message": "No anomalies detected",
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Monitoring failed: {str(e)}")
            self.update_status("ERROR")
            return {
                "status": "error",
                "error": str(e)
            }
    
    async def analyze_logs(self, logs: list, k8s_events: list) -> list:
        """Analyze logs for error patterns"""
        anomalies = []
        error_keywords = ["error", "failed", "exception", "timeout", "crash", "500", "503", "panic"]
        
        for log in logs:
            if any(keyword in log.get("message", "").lower() for keyword in error_keywords):
                anomalies.append({
                    "type": "error_log",
                    "severity": "HIGH" if "critical" in log.get("message", "").lower() else "MEDIUM",
                    "source": log.get("source", "unknown"),
                    "message": log.get("message", ""),
                    "timestamp": log.get("timestamp", datetime.utcnow().isoformat()),
                    "context": log
                })
        
        for event in k8s_events:
            if event.get("type") in ["Warning", "Error"]:
                anomalies.append({
                    "type": "k8s_event",
                    "severity": "HIGH" if event.get("severity") == "critical" else "MEDIUM",
                    "source": f"k8s_{event.get('kind')}",
                    "message": event.get("message", ""),
                    "timestamp": event.get("timestamp", datetime.utcnow().isoformat()),
                    "context": event
                })
        
        return anomalies
    
    async def create_incident(self, anomaly: Dict) -> Dict:
        """Create incident from detected anomaly"""
        return {
            "incident_id": f"INC-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:4]}",
            "title": f"{anomaly['type'].upper()} detected in {anomaly['source']}",
            "description": anomaly['message'],
            "severity": anomaly['severity'],
            "source_log": str(anomaly['context']),
            "timestamp": datetime.utcnow().isoformat()
        }