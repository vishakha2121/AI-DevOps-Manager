from app.agents.base_agent import BaseAgent
from app.services.gemini_service import GeminiService
from typing import Dict, Any
import logging
import json

logger = logging.getLogger(__name__)

class DiagnosisAgent(BaseAgent):
    def __init__(self):
        super().__init__("DiagnosisAgent")
        self.gemini_service = GeminiService()
        
    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Diagnose root cause of incident"""
        self.update_status("ANALYZING")
        
        try:
            incident = context.get("incident", {})
            logs = incident.get("source_log", "")
            
            # Use Gemini AI for intelligent diagnosis
            diagnosis = await self.gemini_service.diagnose_root_cause(logs)
            
            await self.log_action("DIAGNOSIS_COMPLETE", {
                "incident_id": incident.get("incident_id"),
                "root_cause": diagnosis.get("root_cause"),
                "confidence": diagnosis.get("confidence")
            })
            
            self.update_status("DIAGNOSED")
            
            return {
                "status": "diagnosed",
                "incident_id": incident.get("incident_id"),
                "root_cause": diagnosis.get("root_cause"),
                "affected_services": diagnosis.get("affected_services", []),
                "confidence": diagnosis.get("confidence", 0.85),
                "recommendations": diagnosis.get("recommendations", []),
                "timestamp": context.get("timestamp")
            }
            
        except Exception as e:
            logger.error(f"Diagnosis failed: {str(e)}")
            self.update_status("ERROR")
            return {
                "status": "error",
                "error": str(e),
                "fallback_diagnosis": "Unable to determine root cause automatically"
            }