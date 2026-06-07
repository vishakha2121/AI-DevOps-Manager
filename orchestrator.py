from app.agents.monitoring_agent import MonitoringAgent
from app.agents.diagnosis_agent import DiagnosisAgent
from app.agents.fix_agent import FixAgent
from app.agents.deployment_agent import DeploymentAgent
from typing import Dict, Any, List
import logging
from datetime import datetime
import asyncio

logger = logging.getLogger(__name__)

class AgentOrchestrator:
    def __init__(self):
        self.monitoring_agent = MonitoringAgent()
        self.diagnosis_agent = DiagnosisAgent()
        self.fix_agent = FixAgent()
        self.deployment_agent = DeploymentAgent()
        self.workflow_history = []
        
    async def execute_full_workflow(self, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Execute complete autonomous workflow"""
        workflow_id = f"WF-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
        
        logger.info(f"Starting workflow: {workflow_id}")
        
        try:
            # Step 1: Monitoring
            monitor_result = await self.monitoring_agent.execute(context or {})
            
            if monitor_result.get("status") != "anomaly_detected":
                return {
                    "workflow_id": workflow_id,
                    "status": "no_action_needed",
                    "message": "System is healthy",
                    "timestamp": datetime.utcnow().isoformat()
                }
            
            incident = monitor_result.get("incident", {})
            
            # Step 2: Diagnosis
            diagnosis_result = await self.diagnosis_agent.execute({
                "incident": incident,
                "timestamp": datetime.utcnow().isoformat()
            })
            
            # Step 3: Fix Generation
            fix_result = await self.fix_agent.execute({
                "diagnosis": diagnosis_result,
                "incident_id": incident.get("incident_id"),
                "timestamp": datetime.utcnow().isoformat()
            })
            
            # Step 4: Deployment
            deployment_result = await self.deployment_agent.execute({
                "fix": fix_result,
                "incident_id": incident.get("incident_id"),
                "timestamp": datetime.utcnow().isoformat()
            })
            
            workflow_result = {
                "workflow_id": workflow_id,
                "status": "completed",
                "incident_id": incident.get("incident_id"),
                "monitoring": monitor_result,
                "diagnosis": diagnosis_result,
                "fix": fix_result,
                "deployment": deployment_result,
                "timestamp": datetime.utcnow().isoformat()
            }
            
            self.workflow_history.append(workflow_result)
            
            logger.info(f"Workflow {workflow_id} completed successfully")
            return workflow_result
            
        except Exception as e:
            logger.error(f"Workflow {workflow_id} failed: {str(e)}")
            return {
                "workflow_id": workflow_id,
                "status": "failed",
                "error": str(e),
                "timestamp": datetime.utcnow().isoformat()
            }
    
    async def get_agent_status(self) -> Dict[str, Any]:
        """Get status of all agents"""
        return {
            "monitoring": self.monitoring_agent.status,
            "diagnosis": self.diagnosis_agent.status,
            "fix": self.fix_agent.status,
            "deployment": self.deployment_agent.status,
            "timestamp": datetime.utcnow().isoformat()
        }