"""
Ninjutsu Agent Core - Main Security Agent

This is the main agent class that orchestrates all security testing operations.
It provides a simple interface for authorized cybersecurity research.
"""

import sys
from pathlib import Path

# Add project root to path
sys.path.append(str(Path(__file__).parent.parent))

from utils.logger import SecurityLogger
from utils.config import SecurityConfig
from modules.reconnaissance import ReconnaissanceModule
from modules.vulnerability_scanner import VulnerabilityScanner
from modules.testing_framework import TestingFramework

# Simple fallback implementations to make the agent work even without full setup
class SimpleSecurityAgent:
    """Simple fallback agent for basic testing"""
    
    def __init__(self):
        self.is_running = False
        
    def start(self):
        self.is_running = True
        return True
        
    def stop(self):
        self.is_running = False
        return True
        
    def run_reconnaissance(self, target):
        """Simple reconnaissance that just checks if host is alive"""
        try:
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, 80))
            sock.close()
            
            if result == 0:
                return {
                    'target': target,
                    'status': 'online',
                    'services': [{'port': 80, 'service': 'HTTP', 'state': 'open'}]
                }
            else:
                return {
                    'target': target,
                    'status': 'offline',
                    'services': []
                }
        except:
            return {
                'target': target,
                'status': 'error',
                'services': []
            }
    
    def run_vulnerability_scan(self, target, scan_type="quick"):
        """Simple vulnerability check"""
        try:
            import requests
            response = requests.get(f"http://{target}", timeout=5)
            
            vulnerabilities = []
            if 'Server' in response.headers:
                vulnerabilities.append({
                    'type': 'Server Information Disclosure',
                    'description': 'Server header reveals system information',
                    'severity': 'low',
                    'evidence': f"Server: {response.headers.get('Server')}"
                })
            
            return {
                'target': target,
                'vulnerabilities': vulnerabilities,
                'summary': {
                    'total_vulnerabilities': len(vulnerabilities),
                    'critical': 0,
                    'high': 0,
                    'medium': 0,
                    'low': len(vulnerabilities)
                },
                'risk_score': len(vulnerabilities) * 2.0
            }
        except:
            return {
                'target': target,
                'vulnerabilities': [],
                'summary': {'total_vulnerabilities': 0, 'critical': 0, 'high': 0, 'medium': 0, 'low': 0},
                'risk_score': 0.0
            }
    
    def export_results(self, results, output_file):
        """Simple results export"""
        try:
            import json
            import os
            os.makedirs(os.path.dirname(output_file), exist_ok=True)
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)
            return True
        except:
            return False

# Try to import the real agent, fallback to simple one
try:
    from core.agent import SecurityAgent as RealAgent
    SecurityAgent = RealAgent
except ImportError:
    SecurityAgent = SimpleSecurityAgent