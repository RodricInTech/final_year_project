"""
Tests for response module.
"""
import pytest
import json
import tempfile
import os
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.response.response_handler import ResponseHandler, AutomatedResponseSystem
from src.response.automated_actions import AutomatedActions


class TestResponseHandler:
    """Test ResponseHandler class."""
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_response_logs.json')
    
    @pytest.fixture
    def response_handler(self, temp_log_file):
        """Create ResponseHandler instance with temp log file."""
        return ResponseHandler(log_file=temp_log_file)
    
    @pytest.fixture
    def sample_alert(self):
        """Create sample alert data."""
        return {
            'ip_address': '192.168.1.100',
            'threat_score': 0.85,
            'detection_type': 'dos_attack',
            'description': 'Potential DoS attack detected'
        }
    
    def test_response_handler_initialization(self, response_handler):
        """Test ResponseHandler initialization."""
        assert response_handler.log_file is not None
        assert response_handler.alerts == []
        assert response_handler.blocked_ips == {}
        assert response_handler.action_log == []
        assert response_handler.threat_threshold == 3
        assert response_handler.time_window == 60
    
    def test_process_alert_high_threat(self, response_handler, sample_alert):
        """Test processing alert with high threat score."""
        sample_alert['threat_score'] = 0.9
        response = response_handler.process_alert(sample_alert)
        
        assert response['action_taken'] == 'block_ip'
        assert '192.168.1.100' in response_handler.blocked_ips
        assert len(response_handler.alerts) == 1
        assert len(response_handler.action_log) == 1
    
    def test_process_alert_medium_threat(self, response_handler, sample_alert):
        """Test processing alert with medium threat score."""
        sample_alert['threat_score'] = 0.7
        response = response_handler.process_alert(sample_alert)
        
        assert response['action_taken'] == 'flag_ip'
        assert len(response_handler.alerts) == 1
    
    def test_process_alert_low_threat(self, response_handler, sample_alert):
        """Test processing alert with low threat score."""
        sample_alert['threat_score'] = 0.5
        response = response_handler.process_alert(sample_alert)
        
        assert response['action_taken'] == 'log_alert'
        assert len(response_handler.alerts) == 1
    
    def test_process_alert_very_low_threat(self, response_handler, sample_alert):
        """Test processing alert with very low threat score."""
        sample_alert['threat_score'] = 0.3
        response = response_handler.process_alert(sample_alert)
        
        assert response['action_taken'] == 'ignore'
        assert len(response_handler.alerts) == 1
    
    def test_block_ip(self, response_handler):
        """Test IP blocking functionality."""
        response_handler._block_ip('192.168.1.200')
        
        assert '192.168.1.200' in response_handler.blocked_ips
        assert 'blocked_at' in response_handler.blocked_ips['192.168.1.200']
        assert response_handler.blocked_ips['192.168.1.200']['reason'] == 'High threat score'
    
    def test_flag_ip(self, response_handler):
        """Test IP flagging functionality."""
        # This should not raise an error
        response_handler._flag_ip('192.168.1.201')
    
    def test_log_alert(self, response_handler, sample_alert):
        """Test alert logging functionality."""
        # This should not raise an error
        response_handler._log_alert(sample_alert)
    
    def test_get_blocked_ips(self, response_handler, sample_alert):
        """Test getting list of blocked IPs."""
        sample_alert['threat_score'] = 0.9
        response_handler.process_alert(sample_alert)
        
        blocked_ips = response_handler.get_blocked_ips()
        
        assert '192.168.1.100' in blocked_ips
        assert len(blocked_ips) == 1
    
    def test_get_alert_statistics(self, response_handler, sample_alert):
        """Test getting alert statistics."""
        # Process multiple alerts
        for i in range(5):
            alert = sample_alert.copy()
            alert['ip_address'] = f'192.168.1.{i}'
            alert['threat_score'] = 0.5 + (i * 0.1)
            response_handler.process_alert(alert)
        
        stats = response_handler.get_alert_statistics()
        
        assert stats['total_alerts'] == 5
        assert stats['blocked_ips'] > 0
        assert 'actions_by_type' in stats
        assert 'threat_score_distribution' in stats
        assert len(stats['threat_score_distribution']) == 5
    
    def test_log_file_creation(self, response_handler, sample_alert, temp_log_file):
        """Test that log file is created and contains data."""
        response_handler.process_alert(sample_alert)
        
        assert os.path.exists(temp_log_file)
        
        with open(temp_log_file, 'r') as f:
            log_data = json.load(f)
        
        assert 'alerts' in log_data
        assert 'blocked_ips' in log_data
        assert 'action_log' in log_data
        assert len(log_data['alerts']) == 1
    
    def test_multiple_alerts_processing(self, response_handler):
        """Test processing multiple alerts."""
        alerts = [
            {'ip_address': '192.168.1.1', 'threat_score': 0.9, 'detection_type': 'dos', 'description': 'DoS'},
            {'ip_address': '192.168.1.2', 'threat_score': 0.6, 'detection_type': 'probe', 'description': 'Probe'},
            {'ip_address': '192.168.1.3', 'threat_score': 0.3, 'detection_type': 'anomaly', 'description': 'Anomaly'},
        ]
        
        for alert in alerts:
            response_handler.process_alert(alert)
        
        assert len(response_handler.alerts) == 3
        assert len(response_handler.action_log) == 3
        assert response_handler.alerts[0]['action_taken'] == 'block_ip'
        assert response_handler.alerts[1]['action_taken'] == 'flag_ip'
        assert response_handler.alerts[2]['action_taken'] == 'log_alert'


class TestAutomatedResponseSystem:
    """Test AutomatedResponseSystem class."""
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_auto_response_logs.json')
    
    @pytest.fixture
    def auto_response_system(self, temp_log_file):
        """Create AutomatedResponseSystem instance."""
        handler = ResponseHandler(log_file=temp_log_file)
        return AutomatedResponseSystem(handler)
    
    @pytest.fixture
    def sample_alert(self):
        """Create sample alert data."""
        return {
            'ip_address': '192.168.1.100',
            'threat_score': 0.85,
            'detection_type': 'dos_attack',
            'description': 'Potential DoS attack detected'
        }
    
    def test_auto_response_initialization(self, auto_response_system):
        """Test AutomatedResponseSystem initialization."""
        assert auto_response_system.response_handler is not None
        assert auto_response_system.is_active == True
    
    def test_handle_alert_active(self, auto_response_system, sample_alert):
        """Test handling alert when system is active."""
        response = auto_response_system.handle_alert(sample_alert)
        
        assert response is not None
        assert 'action_taken' in response
    
    def test_handle_alert_inactive(self, auto_response_system, sample_alert):
        """Test handling alert when system is inactive."""
        auto_response_system.set_active(False)
        response = auto_response_system.handle_alert(sample_alert)
        
        assert response is None
    
    def test_set_active(self, auto_response_system):
        """Test setting active state."""
        auto_response_system.set_active(False)
        assert auto_response_system.is_active == False
        
        auto_response_system.set_active(True)
        assert auto_response_system.is_active == True
    
    def test_escalation_logic(self, auto_response_system, sample_alert):
        """Test IP escalation after multiple flags."""
        # Flag the same IP multiple times
        for i in range(3):
            alert = sample_alert.copy()
            alert['threat_score'] = 0.65  # Medium threat - gets flagged
            auto_response_system.handle_alert(alert)
        
        # After 3 flags, the IP should be blocked
        assert '192.168.1.100' in auto_response_system.response_handler.blocked_ips


class TestAutomatedActions:
    """Test AutomatedActions class."""
    
    @pytest.fixture
    def temp_log_file(self, temp_directory):
        """Create a temporary log file for testing."""
        return os.path.join(temp_directory, 'test_automated_actions.log')
    
    @pytest.fixture
    def automated_actions(self, temp_log_file):
        """Create AutomatedActions instance."""
        return AutomatedActions(log_file=temp_log_file)
    
    def test_automated_actions_initialization(self, automated_actions):
        """Test AutomatedActions initialization."""
        assert automated_actions.log_file is not None
        assert automated_actions.action_history == []
    
    def test_block_ip(self, automated_actions):
        """Test blocking IP action."""
        action = automated_actions.block_ip('192.168.1.100', duration=3600, reason='Test block')
        
        assert action['action_type'] == 'block_ip'
        assert action['ip_address'] == '192.168.1.100'
        assert action['duration'] == 3600
        assert action['reason'] == 'Test block'
        assert action['status'] == 'executed'
        assert len(automated_actions.action_history) == 1
    
    def test_flag_ip(self, automated_actions):
        """Test flagging IP action."""
        action = automated_actions.flag_ip('192.168.1.101', threat_level='high', reason='Test flag')
        
        assert action['action_type'] == 'flag_ip'
        assert action['ip_address'] == '192.168.1.101'
        assert action['threat_level'] == 'high'
        assert action['reason'] == 'Test flag'
        assert action['status'] == 'executed'
    
    def test_generate_alert(self, automated_actions):
        """Test generating alert action."""
        alert_data = {'type': 'DoS', 'severity': 'high'}
        action = automated_actions.generate_alert(alert_data)
        
        assert action['action_type'] == 'generate_alert'
        assert action['alert_data'] == alert_data
        assert action['status'] == 'executed'
    
    def test_isolate_system(self, automated_actions):
        """Test system isolation action."""
        action = automated_actions.isolate_system('server-001', reason='Compromised')
        
        assert action['action_type'] == 'isolate_system'
        assert action['system_id'] == 'server-001'
        assert action['reason'] == 'Compromised'
        assert action['status'] == 'executed'
    
    def test_update_firewall(self, automated_actions):
        """Test firewall update action."""
        rule = {'source': '192.168.1.0/24', 'action': 'deny'}
        action = automated_actions.update_firewall(rule)
        
        assert action['action_type'] == 'update_firewall'
        assert action['rule'] == rule
        assert action['status'] == 'executed'
    
    def test_notify_admin(self, automated_actions):
        """Test admin notification action."""
        action = automated_actions.notify_admin('Test message', priority='high')
        
        assert action['action_type'] == 'notify_admin'
        assert action['message'] == 'Test message'
        assert action['priority'] == 'high'
        assert action['status'] == 'executed'
    
    def test_execute_response_plan_dos(self, automated_actions):
        """Test executing DoS response plan."""
        context = {'ip_address': '192.168.1.100'}
        actions = automated_actions.execute_response_plan('dos_attack', context)
        
        assert len(actions) == 3  # DoS plan has 3 actions
        assert actions[0]['action_type'] == 'block_ip'
        assert actions[1]['action_type'] == 'generate_alert'
        assert actions[2]['action_type'] == 'notify_admin'
    
    def test_execute_response_plan_probe(self, automated_actions):
        """Test executing Probe response plan."""
        context = {'ip_address': '192.168.1.101'}
        actions = automated_actions.execute_response_plan('probe_attack', context)
        
        assert len(actions) == 2  # Probe plan has 2 actions
        assert actions[0]['action_type'] == 'flag_ip'
        assert actions[1]['action_type'] == 'generate_alert'
    
    def test_execute_response_plan_malware(self, automated_actions):
        """Test executing malware response plan."""
        context = {'ip_address': '192.168.1.102', 'system_id': 'server-001'}
        actions = automated_actions.execute_response_plan('malware', context)
        
        assert len(actions) == 3  # Malware plan has 3 actions
        assert actions[0]['action_type'] == 'isolate_system'
        assert actions[1]['action_type'] == 'block_ip'
        assert actions[2]['action_type'] == 'notify_admin'
    
    def test_execute_response_plan_unknown(self, automated_actions):
        """Test executing response plan for unknown threat."""
        context = {'ip_address': '192.168.1.103'}
        actions = automated_actions.execute_response_plan('unknown_threat', context)
        
        assert len(actions) == 1  # Default response
        assert actions[0]['action_type'] == 'generate_alert'
    
    def test_get_action_history(self, automated_actions):
        """Test getting action history."""
        # Add some actions
        automated_actions.block_ip('192.168.1.1')
        automated_actions.flag_ip('192.168.1.2')
        automated_actions.generate_alert({'type': 'test'})
        
        history = automated_actions.get_action_history(limit=2)
        
        assert len(history) == 2
        assert history[0]['action_type'] == 'flag_ip'
        assert history[1]['action_type'] == 'generate_alert'
    
    def test_get_action_statistics(self, automated_actions):
        """Test getting action statistics."""
        # Add some actions
        automated_actions.block_ip('192.168.1.1')
        automated_actions.flag_ip('192.168.1.2')
        automated_actions.block_ip('192.168.1.3')
        
        stats = automated_actions.get_action_statistics()
        
        assert stats['total_actions'] == 3
        assert 'action_counts' in stats
        assert stats['action_counts']['block_ip'] == 2
        assert stats['action_counts']['flag_ip'] == 1
        assert stats['last_action'] is not None
    
    def test_get_action_statistics_empty(self, automated_actions):
        """Test getting statistics when no actions exist."""
        stats = automated_actions.get_action_statistics()
        
        assert stats['total_actions'] == 0
    
    def test_log_file_writing(self, automated_actions, temp_log_file):
        """Test that actions are written to log file."""
        automated_actions.block_ip('192.168.1.100')
        
        assert os.path.exists(temp_log_file)
        
        with open(temp_log_file, 'r') as f:
            content = f.read()
        
        assert 'block_ip' in content
        assert '192.168.1.100' in content
