from app.agents.base_agent import BaseAgent
from app.services.gemini_service import GeminiService
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class FixAgent(BaseAgent):
    def __init__(self):
        super().__init__("FixAgent")
        self.gemini_service = GeminiService()
        self.fix_templates = {
            "database_connection": "Increase connection pool size and add retry logic",
            "memory_leak": "Implement garbage collection and add memory limits",
            "timeout_error": "Increase timeout threshold and add circuit breaker",
            "null_pointer": "Add null checks and input validation"
        }
        
    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Generate fix for diagnosed issue"""
        self.update_status("GENERATING_FIX")
        
        try:
            diagnosis = context.get("diagnosis", {})
            root_cause = diagnosis.get("root_cause", "")
            
            # Use Gemini AI to generate fix
            fix = await self.gemini_service.generate_fix(root_cause)
            
            # Apply template-based fix if AI fails
            if not fix or fix.get("confidence", 0) < 0.7:
                fix = self.get_template_fix(root_cause)
            
            await self.log_action("FIX_GENERATED", {
                "incident_id": context.get("incident_id"),
                "fix": fix.get("patch"),
                "type": fix.get("fix_type")
            })
            
            self.update_status("FIX_READY")
            
            return {
                "status": "fix_generated",
                "incident_id": context.get("incident_id"),
                "patch": fix.get("patch"),
                "fix_type": fix.get("fix_type", "automated"),
                "verification_steps": fix.get("verification_steps", []),
                "estimated_time": fix.get("estimated_time", "5 minutes"),
                "risk_level": fix.get("risk_level", "LOW"),
                "timestamp": context.get("timestamp")
            }
            
        except Exception as e:
            logger.error(f"Fix generation failed: {str(e)}")
            self.update_status("ERROR")
            return {
                "status": "error",
                "error": str(e),
                "patch": "Restart the service as temporary fix"
            }
    
    def get_template_fix(self, root_cause: str) -> Dict:
        """Get fix from template based on keywords"""
        root_cause_lower = root_cause.lower()
        
        for key, fix_template in self.fix_templates.items():
            if key.replace("_", " ") in root_cause_lower:
                return {
                    "patch": fix_template,
                    "fix_type": "template_based",
                    "confidence": 0.8,
                    "verification_steps": ["Monitor logs for errors", "Check system metrics"],
                    "risk_level": "LOW"
                }
        
        return {
            "patch": "Restart the affected service and monitor for recurrence",
            "fix_type": "generic",
            "confidence": 0.6,
            "verification_steps": ["Restart service", "Check if issue persists"],
            "risk_level": "MEDIUM"
        }