import time
from datetime import datetime
from collections import defaultdict
import json
from pathlib import Path


class ResponseHandler:
    def __init__(self, log_file="response_logs.json"):
        self.log_file = log_file
        self.alerts = []
        self.blocked_ips = {}
        self.rate_limits = defaultdict(list)
        self.response_actions = []

        # Configuration
        self.threat_threshold = 3  # Number of alerts before action
        self.time_window = 60  # Seconds to consider
        self.action_log = []

    def process_alert(self, alert_data):
        """
        Process an alert and determine response action

        alert_data should contain:
        - timestamp
        - ip_address
        - threat_score
        - detection_type
        - description
        """
        alert = {
            "timestamp": datetime.now().isoformat(),
            "action_taken": None,
            **alert_data,
        }

        # Determine threat severity
        threat_score = alert.get("threat_score", 0.5)

        # Determine action based on threat score
        if threat_score > 0.8:
            action = "block_ip"
            alert["action_taken"] = action
            self._block_ip(alert["ip_address"])

        elif threat_score > 0.6:
            action = "flag_ip"
            alert["action_taken"] = action
            self._flag_ip(alert["ip_address"])

        elif threat_score > 0.4:
            action = "log_alert"
            alert["action_taken"] = action
            self._log_alert(alert)

        else:
            action = "ignore"
            alert["action_taken"] = action

        # Store alert
        self.alerts.append(alert)

        # Log action
        self._log_action(alert)

        return alert

    def _block_ip(self, ip_address):
        """Simulate IP blocking"""
        self.blocked_ips[ip_address] = {
            "blocked_at": datetime.now().isoformat(),
            "reason": "High threat score",
        }
        print(f"🚫 IP {ip_address} has been blocked")

    def _flag_ip(self, ip_address):
        """Flag IP for monitoring"""
        print(f"⚠️ IP {ip_address} has been flagged for monitoring")

    def _log_alert(self, alert):
        """Log alert without immediate action"""
        print(f"📝 Alert logged: {alert.get('description', 'No description')}")

    def _log_action(self, alert):
        """Log all actions taken"""
        log_entry = {
            "timestamp": alert["timestamp"],
            "ip": alert.get("ip_address", "unknown"),
            "action": alert["action_taken"],
            "description": alert.get("description", "No description"),
            "threat_score": alert.get("threat_score", 0),
        }
        self.action_log.append(log_entry)

        # Save to file
        self._save_log()

    def _save_log(self):
        """Save action log to file"""
        log_path = Path(self.log_file)
        try:
            with open(log_path, "w") as f:
                json.dump(
                    {
                        "alerts": self.alerts,
                        "blocked_ips": self.blocked_ips,
                        "action_log": self.action_log,
                    },
                    f,
                    indent=2,
                )
        except Exception as e:
            print(f"Error saving log: {e}")

    def get_blocked_ips(self):
        """Get list of blocked IPs"""
        return list(self.blocked_ips.keys())

    def get_alert_statistics(self):
        """Get statistics about alerts"""
        stats = {
            "total_alerts": len(self.alerts),
            "blocked_ips": len(self.blocked_ips),
            "actions_by_type": defaultdict(int),
            "threat_score_distribution": [],
        }

        for alert in self.alerts:
            action = alert.get("action_taken", "unknown")
            stats["actions_by_type"][action] += 1
            stats["threat_score_distribution"].append(alert.get("threat_score", 0))

        return stats


# Automated response system
class AutomatedResponseSystem:
    def __init__(self, response_handler):
        self.response_handler = response_handler
        self.is_active = True

    def handle_alert(self, alert_data):
        """Main entry point for handling alerts"""
        if not self.is_active:
            return None

        # Process alert through handler
        response = self.response_handler.process_alert(alert_data)

        # Additional automated responses
        if response["action_taken"] == "block_ip":
            self._notify_admin(response)
        elif response["action_taken"] == "flag_ip":
            self._escalate_if_needed(response)

        return response

    def _notify_admin(self, response):
        """Simulate sending notification to admin"""
        print(f"📧 ALERT: Blocked IP {response.get('ip_address')} - Admin notified")

    def _escalate_if_needed(self, response):
        """Escalate flagged IP if multiple alerts occur"""
        ip = response.get("ip_address")
        # Check if IP has been flagged multiple times
        flagged_count = sum(
            1
            for alert in self.response_handler.alerts
            if alert.get("ip_address") == ip and alert.get("action_taken") == "flag_ip"
        )

        if flagged_count >= 3:
            # Escalate to block
            print(
                f"🚨 Escalating: IP {ip} flagged {flagged_count} times, recommending block"
            )
            self.response_handler._block_ip(ip)

    def set_active(self, active):
        """Enable or disable automated responses"""
        self.is_active = active
        state = "enabled" if active else "disabled"
        print(f"Automated response system {state}")


# Example usage
if __name__ == "__main__":
    # Initialize response system
    handler = ResponseHandler("logs/responses.json")
    auto_response = AutomatedResponseSystem(handler)

    # Test with some alerts
    sample_alerts = [
        {
            "ip_address": "192.168.1.100",
            "threat_score": 0.9,
            "detection_type": "dos_attack",
            "description": "Potential DoS attack detected",
        },
        {
            "ip_address": "192.168.1.101",
            "threat_score": 0.6,
            "detection_type": "port_scan",
            "description": "Port scanning detected",
        },
        {
            "ip_address": "192.168.1.102",
            "threat_score": 0.3,
            "detection_type": "anomaly",
            "description": "Unusual traffic pattern",
        },
    ]

    print("Processing sample alerts...")
    for alert in sample_alerts:
        response = auto_response.handle_alert(alert)
        print(f"Processed: {alert['ip_address']} -> {response['action_taken']}")

    # Show statistics
    stats = handler.get_alert_statistics()
    print("\nAlert Statistics:")
    print(f"Total Alerts: {stats['total_alerts']}")
    print(f"Blocked IPs: {stats['blocked_ips']}")
    print("Actions taken:", dict(stats["actions_by_type"]))
