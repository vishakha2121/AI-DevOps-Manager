from app.agents.base_agent import BaseAgent
from app.services.cicd_simulator import CICDSimulator
from typing import Dict, Any
import logging
import uuid
from datetime import datetime

logger = logging.getLogger(__name__)

class DeploymentAgent(BaseAgent):
    def __init__(self):
        super().__init__("DeploymentAgent")
        self.cicd_simulator = CICDSimulator()
        self.deployment_history = []
        
    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Deploy the fix to affected systems"""
        self.update_status("PREPARING_DEPLOYMENT")
        
        try:
            fix = context.get("fix", {})
            patch = fix.get("patch", "")
            incident_id = context.get("incident_id")
            
            # Simulate CI/CD pipeline
            deployment_id = f"DEPLOY-{uuid.uuid4().hex[:8].upper()}"
            
            await self.log_action("DEPLOYMENT_STARTED", {
                "deployment_id": deployment_id,
                "incident_id": incident_id,
                "patch_preview": patch[:100]
            })
            
            self.update_status("DEPLOYING")
            
            # Execute deployment through simulator
            deployment_result = await self.cicd_simulator.deploy(patch, deployment_id)
            
            if deployment_result.get("success"):
                await self.log_action("DEPLOYMENT_SUCCESS", {
                    "deployment_id": deployment_id,
                    "duration": deployment_result.get("duration")
                })
                self.update_status("DEPLOYED")
            else:
                await self.log_action("DEPLOYMENT_FAILED", {
                    "deployment_id": deployment_id,
                    "error": deployment_result.get("error")
                })
                self.update_status("FAILED")
            
            self.deployment_history.append({
                "deployment_id": deployment_id,
                "incident_id": incident_id,
                "timestamp": datetime.utcnow().isoformat(),
                "result": deployment_result
            })
            
            return {
                "status": "deployed" if deployment_result.get("success") else "failed",
                "deployment_id": deployment_id,
                "incident_id": incident_id,
                "patch_applied": patch,
                "rollback_plan": deployment_result.get("rollback_plan", "Manual rollback required"),
                "deployment_logs": deployment_result.get("logs", []),
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            logger.error(f"Deployment failed: {str(e)}")
            self.update_status("ERROR")
            return {
                "status": "error",
                "error": str(e),
                "deployment_id": None
            }
    
    async def rollback(self, deployment_id: str) -> Dict[str, Any]:
        """Rollback a failed deployment"""
        self.update_status("ROLLING_BACK")
        
        result = await self.cicd_simulator.rollback(deployment_id)
        
        await self.log_action("ROLLBACK_EXECUTED", {
            "deployment_id": deployment_id,
            "success": result.get("success")
        })
        
        return result