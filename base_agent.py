from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.status = "IDLE"
        self.actions_history = []
        
    @abstractmethod
    async def execute(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Execute agent's primary function"""
        pass
    
    async def log_action(self, action: str, details: Dict[str, Any]):
        """Log agent action for audit trail"""
        log_entry = {
            "agent": self.name,
            "action": action,
            "details": details,
            "timestamp": datetime.utcnow().isoformat()
        }
        self.actions_history.append(log_entry)
        logger.info(f"[{self.name}] {action}: {details}")
        
    def update_status(self, status: str):
        """Update agent status"""
        self.status = status
        logger.info(f"[{self.name}] Status changed to: {status}")
        
    async def collaborate(self, other_agent: 'BaseAgent', data: Dict[str, Any]) -> Dict[str, Any]:
        """Collaborate with another agent"""
        logger.info(f"[{self.name}] Collaborating with {other_agent.name}")
        return await other_agent.execute(data)