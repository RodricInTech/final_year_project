"""
Automated Actions Module for ACDS Response System
"""

import json
import logging
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path


class AutomatedActions:
    """Automated response actions for detected threats"""
    
    def __init__(self, log_file: str = "results/logs/actions.log"):
        """
        Initialize automated actions
        
        Args:
            log_file: Path to action log file
        """
        self.log_file = Path(log_file)
        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        self.logger = logging.getLogger(__name__)
        
        # Action history
        self.action_history = []
    
    def block_ip(self, ip_address: str, duration: int = 3600, reason: str = "Threat detected") -> dict:
        """
        Simulate blocking an IP address
        
        Args:
            ip_address: IP address to block
            duration: Block duration in seconds
            reason: Reason for blocking
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "block_ip",
            "ip_address": ip_address,
            "duration": duration,
            "reason": reason,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.warning(f"Blocked IP {ip_address} for {duration} seconds: {reason}")
        
        return action
    
    def flag_ip(self, ip_address: str, threat_level: str = "high", reason: str = "Suspicious activity") -> dict:
        """
        Flag an IP address for monitoring
        
        Args:
            ip_address: IP address to flag
            threat_level: Threat level (low, medium, high)
            reason: Reason for flagging
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "flag_ip",
            "ip_address": ip_address,
            "threat_level": threat_level,
            "reason": reason,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.info(f"Flagged IP {ip_address} with threat level {threat_level}: {reason}")
        
        return action
    
    def generate_alert(self, alert_data: Dict) -> dict:
        """
        Generate a security alert
        
        Args:
            alert_data: Dictionary containing alert details
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "generate_alert",
            "alert_data": alert_data,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.warning(f"Security alert generated: {alert_data}")
        
        return action
    
    def isolate_system(self, system_id: str, reason: str = "Compromised system") -> dict:
        """
        Simulate isolating a system from the network
        
        Args:
            system_id: ID of the system to isolate
            reason: Reason for isolation
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "isolate_system",
            "system_id": system_id,
            "reason": reason,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.critical(f"System {system_id} isolated: {reason}")
        
        return action
    
    def update_firewall(self, rule: Dict) -> dict:
        """
        Simulate updating firewall rules
        
        Args:
            rule: Dictionary containing firewall rule details
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "update_firewall",
            "rule": rule,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.info(f"Firewall rule updated: {rule}")
        
        return action
    
    def notify_admin(self, message: str, priority: str = "high") -> dict:
        """
        Simulate sending notification to administrator
        
        Args:
            message: Notification message
            priority: Priority level (low, medium, high)
        
        Returns:
            Action result dictionary
        """
        action = {
            "action_type": "notify_admin",
            "message": message,
            "priority": priority,
            "timestamp": datetime.now().isoformat(),
            "status": "executed"
        }
        
        self._log_action(action)
        self.logger.info(f"Admin notification sent (priority: {priority}): {message}")
        
        return action
    
    def execute_response_plan(self, threat_type: str, context: Dict) -> List[dict]:
        """
        Execute a predefined response plan based on threat type
        
        Args:
            threat_type: Type of threat detected
            context: Context information about the threat
        
        Returns:
            List of executed actions
        """
        response_plans = {
            "dos_attack": [
                lambda: self.block_ip(context.get("ip_address", "unknown"), duration=1800),
                lambda: self.generate_alert({"type": "DoS", "severity": "high"}),
                lambda: self.notify_admin("DoS attack detected", priority="high"),
            ],
            "probe_attack": [
                lambda: self.flag_ip(context.get("ip_address", "unknown"), threat_level="medium"),
                lambda: self.generate_alert({"type": "Probe", "severity": "medium"}),
            ],
            "malware": [
                lambda: self.isolate_system(context.get("system_id", "unknown")),
                lambda: self.block_ip(context.get("ip_address", "unknown"), duration=7200),
                lambda: self.notify_admin("Malware detected", priority="critical"),
            ],
            "unauthorized_access": [
                lambda: self.flag_ip(context.get("ip_address", "unknown"), threat_level="high"),
                lambda: self.generate_alert({"type": "Unauthorized Access", "severity": "high"}),
                lambda: self.notify_admin("Unauthorized access attempt", priority="high"),
            ],
        }
        
        actions = []
        if threat_type in response_plans:
            for action_func in response_plans[threat_type]:
                try:
                    action = action_func()
                    actions.append(action)
                except Exception as e:
                    self.logger.error(f"Failed to execute action: {e}")
        else:
            # Default response for unknown threats
            actions.append(self.generate_alert({
                "type": threat_type,
                "severity": "medium",
                "context": context
            }))
        
        return actions
    
    def _log_action(self, action: Dict):
        """Log action to file and history"""
        self.action_history.append(action)
        
        with open(self.log_file, "a") as f:
            f.write(json.dumps(action) + "\n")
    
    def get_action_history(self, limit: int = 100) -> List[Dict]:
        """
        Get recent action history
        
        Args:
            limit: Maximum number of actions to return
        
        Returns:
            List of recent actions
        """
        return self.action_history[-limit:]
    
    def get_action_statistics(self) -> Dict:
        """
        Get statistics about executed actions
        
        Returns:
            Dictionary with action statistics
        """
        if not self.action_history:
            return {"total_actions": 0}
        
        action_counts = {}
        for action in self.action_history:
            action_type = action["action_type"]
            action_counts[action_type] = action_counts.get(action_type, 0) + 1
        
        return {
            "total_actions": len(self.action_history),
            "action_counts": action_counts,
            "last_action": self.action_history[-1] if self.action_history else None
        }
