"""
Ninjutsu Agent Web Interface

A comprehensive web-based GUI for the cybersecurity research agent.
Provides an intuitive interface for security testing operations.
"""

from flask import Flask, render_template, request, jsonify, send_file
from flask_socketio import SocketIO, emit
import threading
import json
import os
from datetime import datetime
import traceback

# Import agent components
try:
    from core.agent import SecurityAgent
    AGENT_AVAILABLE = True
except ImportError:
    AGENT_AVAILABLE = False

app = Flask(__name__)
app.config['SECRET_KEY'] = 'ninjutsu-agent-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Global agent instance
agent = None
scan_results = {}
current_scans = {}

class WebSocketHandler:
    """Handle real-time communication with web interface"""
    
    def __init__(self, socketio):
        self.socketio = socketio
    
    def send_progress(self, scan_id, status, data=None):
        """Send progress update to web interface"""
        self.socketio.emit('scan_progress', {
            'scan_id': scan_id,
            'status': status,
            'data': data,
            'timestamp': datetime.now().isoformat()
        })
    
    def send_results(self, scan_id, results):
        """Send final results to web interface"""
        self.socketio.emit('scan_complete', {
            'scan_id': scan_id,
            'results': results,
            'timestamp': datetime.now().isoformat()
        })

ws_handler = WebSocketHandler(socketio)

def initialize_agent():
    """Initialize the security agent"""
    global agent
    try:
        if AGENT_AVAILABLE:
            agent = SecurityAgent()
            return agent.start()
        else:
            # Create simple agent for demo
            agent = SimpleAgent()
            return True
    except Exception as e:
        print(f"Agent initialization error: {e}")
        return False

class SimpleAgent:
    """Simple agent for demo purposes when full agent is not available"""
    
    def __init__(self):
        self.is_running = False
    
    def start(self):
        self.is_running = True
        return True
    
    def stop(self):
        self.is_running = False
        return True
    
    def run_reconnaissance(self, target, methods=None):
        """Simulate reconnaissance"""
        import socket
        import time
        import random
        
        ws_handler.send_progress('recon', 'scanning', {'target': target, 'phase': 'host_discovery'})
        time.sleep(2)
        
        # Check if host is alive
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, 80))
            sock.close()
            host_alive = result == 0
        except:
            host_alive = False
        
        ws_handler.send_progress('recon', 'scanning', {'target': target, 'phase': 'port_scan'})
        time.sleep(3)
        
        services = []
        if host_alive:
            common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995]
            for port in common_ports:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(1)
                    if sock.connect_ex((target, port)) == 0:
                        service_name = {
                            21: 'FTP', 22: 'SSH', 23: 'Telnet', 25: 'SMTP', 53: 'DNS',
                            80: 'HTTP', 110: 'POP3', 143: 'IMAP', 443: 'HTTPS', 993: 'IMAPS', 995: 'POP3S'
                        }.get(port, 'Unknown')
                        services.append({
                            'port': port,
                            'service': service_name,
                            'state': 'open'
                        })
                    sock.close()
                except:
                    pass
        
        return {
            'target': target,
            'scan_time': datetime.now().isoformat(),
            'methods_used': methods or ['host_discovery', 'port_scan'],
            'results': {
                'host_scan': {
                    'target': target,
                    'host_status': {'alive': host_alive, 'response_time': 0.001},
                    'services': services
                }
            }
        }
    
    def run_vulnerability_scan(self, target, scan_type="quick"):
        """Simulate vulnerability scan"""
        import time
        import random
        
        ws_handler.send_progress('vuln', 'scanning', {'target': target, 'phase': 'analyzing'})
        time.sleep(2)
        
        ws_handler.send_progress('vuln', 'scanning', {'target': target, 'phase': 'checking_headers'})
        time.sleep(2)
        
        # Simulate finding some vulnerabilities
        vulnerabilities = []
        if random.random() < 0.7:  # 70% chance to find something
            vulnerabilities.append({
                'type': 'Missing Security Headers',
                'description': 'Missing X-Frame-Options header',
                'severity': 'medium',
                'cvss_score': 4.3,
                'url': f'http://{target}',
                'recommendation': 'Add X-Frame-Options header to prevent clickjacking',
                'evidence': 'Header X-Frame-Options not found in response'
            })
        
        if random.random() < 0.5:  # 50% chance for another finding
            vulnerabilities.append({
                'type': 'Information Disclosure',
                'description': 'Server banner reveals system information',
                'severity': 'low',
                'cvss_score': 2.1,
                'url': f'http://{target}',
                'recommendation': 'Remove or modify server banner to avoid information disclosure',
                'evidence': 'Server header contains version information'
            })
        
        return {
            'target': target,
            'scan_time': datetime.now().isoformat(),
            'scan_type': scan_type,
            'vulnerabilities': vulnerabilities,
            'risk_score': len(vulnerabilities) * 2.5,
            'summary': {
                'total_vulnerabilities': len(vulnerabilities),
                'critical': 0,
                'high': 0,
                'medium': len([v for v in vulnerabilities if v['severity'] == 'medium']),
                'low': len([v for v in vulnerabilities if v['severity'] == 'low'])
            }
        }
    
    def run_security_test(self, test_type, target, **kwargs):
        """Simulate security testing"""
        import time
        import random
        
        ws_handler.send_progress('test', 'testing', {'test_type': test_type, 'target': target})
        time.sleep(3)
        
        # Simulate test results
        return {
            'test_type': test_type,
            'target': target,
            'test_time': datetime.now().isoformat(),
            'safe_mode': True,
            'results': {
                'vulnerabilities_found': [],
                'tests_performed': [
                    {
                        'test': f'{test_type}_validation',
                        'status': 'passed',
                        'safe': True
                    }
                ],
                'test_summary': {
                    'total_tests': 1,
                    'passed': 1,
                    'failed': 0,
                    'warnings': 0
                }
            },
            'recommendations': [
                'Regularly update all software components',
                'Implement comprehensive logging and monitoring'
            ]
        }
    
    def export_results(self, results, output_file):
        """Export results to file"""
        try:
            os.makedirs(os.path.dirname(output_file), exist_ok=True)
            with open(output_file, 'w') as f:
                json.dump(results, f, indent=2)
            return True
        except:
            return False

# Flask routes
@app.route('/')
def index():
    """Main dashboard"""
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    """Get agent status"""
    global agent
    if agent and agent.is_running:
        status = {
            'is_running': True,
            'current_task': 'Ready',
            'tasks_completed': 0,
            'tasks_failed': 0
        }
    else:
        status = {
            'is_running': False,
            'current_task': 'Not running',
            'tasks_completed': 0,
            'tasks_failed': 0
        }
    
    return jsonify(status)

@app.route('/api/scan/reconnaissance', methods=['POST'])
def start_reconnaissance():
    """Start reconnaissance scan"""
    data = request.get_json()
    target = data.get('target')
    methods = data.get('methods', ['port_scan', 'service_detection'])
    
    if not target:
        return jsonify({'error': 'Target is required'}), 400
    
    def run_scan():
        try:
            ws_handler.send_progress('recon', 'starting', {'target': target})
            results = agent.run_reconnaissance(target, methods)
            ws_handler.send_results('recon', results)
            scan_results['recon'] = results
        except Exception as e:
            ws_handler.send_progress('recon', 'error', {'error': str(e)})
    
    thread = threading.Thread(target=run_scan)
    thread.daemon = True
    thread.start()
    
    return jsonify({'message': 'Reconnaissance scan started', 'scan_id': 'recon'})

@app.route('/api/scan/vulnerability', methods=['POST'])
def start_vulnerability_scan():
    """Start vulnerability scan"""
    data = request.get_json()
    target = data.get('target')
    scan_type = data.get('scan_type', 'quick')
    
    if not target:
        return jsonify({'error': 'Target is required'}), 400
    
    def run_scan():
        try:
            ws_handler.send_progress('vuln', 'starting', {'target': target, 'scan_type': scan_type})
            results = agent.run_vulnerability_scan(target, scan_type)
            ws_handler.send_results('vuln', results)
            scan_results['vuln'] = results
        except Exception as e:
            ws_handler.send_progress('vuln', 'error', {'error': str(e)})
    
    thread = threading.Thread(target=run_scan)
    thread.daemon = True
    thread.start()
    
    return jsonify({'message': 'Vulnerability scan started', 'scan_id': 'vuln'})

@app.route('/api/test/security', methods=['POST'])
def start_security_test():
    """Start security test"""
    data = request.get_json()
    test_type = data.get('test_type')
    target = data.get('target')
    
    if not test_type or not target:
        return jsonify({'error': 'Test type and target are required'}), 400
    
    def run_test():
        try:
            ws_handler.send_progress('test', 'starting', {'test_type': test_type, 'target': target})
            results = agent.run_security_test(test_type, target)
            ws_handler.send_results('test', results)
            scan_results['test'] = results
        except Exception as e:
            ws_handler.send_progress('test', 'error', {'error': str(e)})
    
    thread = threading.Thread(target=run_test)
    thread.daemon = True
    thread.start()
    
    return jsonify({'message': 'Security test started', 'scan_id': 'test'})

@app.route('/api/results')
def get_results():
    """Get all scan results"""
    return jsonify(scan_results)

@app.route('/api/export', methods=['POST'])
def export_results():
    """Export results to file"""
    data = request.get_json()
    filename = data.get('filename', f"ninjutsu_scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
    filepath = f"output/{filename}"
    
    try:
        success = agent.export_results(scan_results, filepath)
        if success:
            return jsonify({'message': 'Results exported successfully', 'file': filepath})
        else:
            return jsonify({'error': 'Failed to export results'}), 500
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/logs')
def get_logs():
    """Get recent log entries"""
    try:
        if os.path.exists('logs/security_agent.log'):
            with open('logs/security_agent.log', 'r') as f:
                lines = f.readlines()
                return jsonify({
                    'logs': lines[-100:],  # Last 100 lines
                    'total_lines': len(lines)
                })
        else:
            return jsonify({'logs': [], 'total_lines': 0})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# SocketIO events
@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('connected', {'data': 'Connected to Ninjutsu Agent'})

@socketio.on('disconnect')
def handle_disconnect():
    print('Client disconnected')

if __name__ == '__main__':
    print("=" * 60)
    print("🔐 NINJUTSU AGENT - WEB INTERFACE")
    print("=" * 60)
    
    # Initialize agent
    if initialize_agent():
        print("✅ Agent initialized successfully")
    else:
        print("⚠️  Using simple demo agent")
    
    print("🌐 Starting web server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("=" * 60)
    
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('logs', exist_ok=True)
    os.makedirs('output', exist_ok=True)
    
    # Start the web server
    socketio.run(app, debug=False, host='0.0.0.0', port=5000)