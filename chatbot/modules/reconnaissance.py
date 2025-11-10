"""
Reconnaissance Module

Provides authorized information gathering and reconnaissance capabilities
for cybersecurity research and testing. All operations are subject to
strict authorization and rate limiting controls.
"""

import socket
import threading
import time
from typing import Dict, List, Any, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed
import ipaddress
from datetime import datetime
import json

# Add project root to path
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))

from utils.logger import SecurityLogger
from utils.config import SecurityConfig


class ReconnaissanceModule:
    """
    Reconnaissance and information gathering module for authorized security testing
    """
    
    def __init__(self, config: SecurityConfig, logger: SecurityLogger):
        """Initialize reconnaissance module"""
        self.config = config
        self.logger = logger
        self.rate_limiter = RateLimiter(
            max_requests=config.get_rate_limit('reconnaissance'),
            time_window=60
        )
        
        # Common ports for scanning
        self.common_ports = [
            21, 22, 23, 25, 53, 80, 110, 143, 443, 993, 995,  # Common services
            1433, 1521, 2049, 3306, 3389, 5432, 5900, 6379,  # Database and remote access
            8080, 8443, 9200, 27017                           # Web and NoSQL
        ]
        
        # Service signatures for detection
        self.service_signatures = {
            21: "FTP",
            22: "SSH",
            23: "Telnet",
            25: "SMTP",
            53: "DNS",
            80: "HTTP",
            110: "POP3",
            143: "IMAP",
            443: "HTTPS",
            993: "IMAPS",
            995: "POP3S",
            1433: "MSSQL",
            1521: "Oracle",
            2049: "NFS",
            3306: "MySQL",
            3389: "RDP",
            5432: "PostgreSQL",
            5900: "VNC",
            6379: "Redis",
            8080: "HTTP-Alt",
            8443: "HTTPS-Alt",
            9200: "Elasticsearch",
            27017: "MongoDB"
        }
    
    def run_scan(self, target: str, methods: List[str] = None) -> Dict[str, Any]:
        """
        Run reconnaissance scan on target
        
        Args:
            target: Target for reconnaissance (IP, domain, or network)
            methods: List of reconnaissance methods to use
            
        Returns:
            Dictionary containing scan results
        """
        # Check authorization
        if not self.config.is_target_allowed(target):
            raise PermissionError(f"Target {target} is not authorized for scanning")
        
        # Rate limiting check
        if not self.rate_limiter.allow_request():
            raise RuntimeError("Rate limit exceeded for reconnaissance operations")
        
        methods = methods or self.config.get('reconnaissance.methods', [])
        results = {
            'target': target,
            'scan_time': datetime.now().isoformat(),
            'methods_used': methods,
            'results': {}
        }
        
        self.logger.info(f"Starting reconnaissance on {target}")
        self.logger.log_scan_start('reconnaissance', target, self.config.get('authorization.user'))
        
        try:
            # Network range detection
            if '/' in target:
                results['results']['network_scan'] = self._scan_network_range(target, methods)
            else:
                # Single target scan
                results['results']['host_scan'] = self._scan_single_host(target, methods)
            
            # Log completion
            findings_count = self._count_findings(results['results'])
            self.logger.log_scan_complete('reconnaissance', target, 
                                         self.config.get('authorization.user'), findings_count)
            
        except Exception as e:
            self.logger.error(f"Reconnaissance scan failed for {target}: {str(e)}")
            raise
        
        return results
    
    def _scan_network_range(self, network: str, methods: List[str]) -> Dict[str, Any]:
        """Scan network range for active hosts"""
        results = {
            'network': network,
            'active_hosts': [],
            'scan_details': {}
        }
        
        try:
            net = ipaddress.ip_network(network, strict=False)
            host_count = min(len(list(net.hosts())), self.config.get('reconnaissance.max_targets', 100))
            
            self.logger.info(f"Scanning network {network} with {host_count} hosts")
            
            # Use threading for concurrent host discovery
            with ThreadPoolExecutor(max_workers=10) as executor:
                futures = []
                for host in list(net.hosts())[:host_count]:
                    if 'host_discovery' in methods:
                        future = executor.submit(self._check_host_alive, str(host))
                        futures.append(future)
                
                for future in as_completed(futures):
                    try:
                        host_result = future.result(timeout=5)
                        if host_result['alive']:
                            results['active_hosts'].append(host_result)
                    except Exception as e:
                        self.logger.debug(f"Host scan error: {str(e)}")
            
            results['scan_details']['total_hosts'] = host_count
            results['scan_details']['active_hosts'] = len(results['active_hosts'])
            
        except Exception as e:
            self.logger.error(f"Network scan failed: {str(e)}")
            results['error'] = str(e)
        
        return results
    
    def _scan_single_host(self, target: str, methods: List[str]) -> Dict[str, Any]:
        """Scan single host for services and information"""
        results = {
            'target': target,
            'services': [],
            'os_info': None,
            'network_info': {}
        }
        
        # Host discovery
        if 'host_discovery' in methods:
            host_status = self._check_host_alive(target)
            results['host_status'] = host_status
            if not host_status['alive']:
                return results
        
        # Port scanning
        if 'port_scan' in methods:
            results['services'] = self._scan_ports(target)
        
        # Service detection
        if 'service_detection' in methods:
            results['service_details'] = self._detect_services(target, results['services'])
        
        # OS detection
        if 'os_detection' in methods:
            results['os_info'] = self._detect_os(target)
        
        # Network information
        results['network_info'] = self._get_network_info(target)
        
        return results
    
    def _check_host_alive(self, target: str) -> Dict[str, Any]:
        """Check if host is alive using ping"""
        result = {
            'target': target,
            'alive': False,
            'response_time': None
        }
        
        try:
            # Use socket connection test as alternative to ping
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            start_time = time.time()
            
            result['alive'] = (sock.connect_ex((target, 80)) == 0) or (sock.connect_ex((target, 443)) == 0)
            result['response_time'] = time.time() - start_time
            
            sock.close()
            
        except Exception as e:
            self.logger.debug(f"Host discovery failed for {target}: {str(e)}")
        
        return result
    
    def _scan_ports(self, target: str) -> List[Dict[str, Any]]:
        """Scan common ports on target"""
        open_ports = []
        
        def scan_port(port):
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(1)
                result = sock.connect_ex((target, port))
                sock.close()
                
                if result == 0:
                    service = self.service_signatures.get(port, "Unknown")
                    return {
                        'port': port,
                        'service': service,
                        'state': 'open'
                    }
            except Exception:
                pass
            return None
        
        # Scan ports concurrently
        with ThreadPoolExecutor(max_workers=50) as executor:
            futures = [executor.submit(scan_port, port) for port in self.common_ports]
            
            for future in as_completed(futures):
                result = future.result()
                if result:
                    open_ports.append(result)
        
        return sorted(open_ports, key=lambda x: x['port'])
    
    def _detect_services(self, target: str, open_ports: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Detect service versions and details"""
        service_details = []
        
        for port_info in open_ports:
            port = port_info['port']
            service_detail = {
                'port': port,
                'service': port_info['service'],
                'version': 'Unknown',
                'banner': None,
                'protocol': 'tcp'
            }
            
            try:
                # Simple banner grabbing
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(3)
                sock.connect((target, port))
                
                # Send HTTP request for web services
                if port in [80, 8080, 8000, 9000]:
                    sock.send(b"GET / HTTP/1.0\r\nHost: " + target.encode() + b"\r\n\r\n")
                
                banner = sock.recv(1024).decode('utf-8', errors='ignore')
                sock.close()
                
                if banner:
                    service_detail['banner'] = banner.strip()
                    
                    # Try to extract version information
                    if 'Apache' in banner:
                        service_detail['version'] = 'Apache'
                    elif 'nginx' in banner:
                        service_detail['version'] = 'nginx'
                    elif 'Microsoft' in banner:
                        service_detail['version'] = 'Microsoft IIS'
                
            except Exception as e:
                self.logger.debug(f"Service detection failed for port {port}: {str(e)}")
            
            service_details.append(service_detail)
        
        return service_details
    
    def _detect_os(self, target: str) -> Dict[str, Any]:
        """Attempt to detect operating system"""
        os_info = {
            'type': 'Unknown',
            'version': 'Unknown',
            'confidence': 'Low'
        }
        
        try:
            # TTL-based OS detection
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            start_time = time.time()
            
            # Try to connect and measure response patterns
            sock.connect((target, 80))
            response_time = time.time() - start_time
            sock.close()
            
            # Simple heuristic based on response patterns
            if response_time < 0.01:
                os_info['type'] = 'Likely Linux/Unix'
                os_info['confidence'] = 'Medium'
            elif response_time < 0.1:
                os_info['type'] = 'Likely Windows'
                os_info['confidence'] = 'Medium'
            
        except Exception as e:
            self.logger.debug(f"OS detection failed for {target}: {str(e)}")
        
        return os_info
    
    def _get_network_info(self, target: str) -> Dict[str, Any]:
        """Get basic network information about target"""
        network_info = {}
        
        try:
            # Resolve hostname if IP provided
            try:
                ip = ipaddress.ip_address(target)
                hostname = socket.gethostbyaddr(target)[0]
                network_info['hostname'] = hostname
                network_info['ip_address'] = target
                network_info['ip_version'] = ip.version
            except:
                # Target is likely a hostname
                network_info['hostname'] = target
                network_info['ip_address'] = socket.gethostbyname(target)
                network_info['ip_version'] = 4
            
            # Get additional network details
            network_info['port'] = target
            
        except Exception as e:
            self.logger.debug(f"Network info gathering failed for {target}: {str(e)}")
        
        return network_info
    
    def _count_findings(self, results: Dict[str, Any]) -> int:
        """Count total findings in results"""
        count = 0
        
        if 'network_scan' in results:
            network_results = results['network_scan']
            count += network_results.get('scan_details', {}).get('active_hosts', 0)
        
        if 'host_scan' in results:
            host_results = results['host_scan']
            count += len(host_results.get('services', []))
        
        return count


class RateLimiter:
    """Simple rate limiter for API calls and scanning operations"""
    
    def __init__(self, max_requests: int, time_window: int = 60):
        """
        Initialize rate limiter
        
        Args:
            max_requests: Maximum number of requests allowed
            time_window: Time window in seconds
        """
        self.max_requests = max_requests
        self.time_window = time_window
        self.requests = []
        self.lock = threading.Lock()
    
    def allow_request(self) -> bool:
        """Check if request is allowed under rate limit"""
        with self.lock:
            now = time.time()
            
            # Remove old requests outside time window
            self.requests = [req_time for req_time in self.requests 
                           if now - req_time < self.time_window]
            
            # Check if under limit
            if len(self.requests) < self.max_requests:
                self.requests.append(now)
                return True
            
            return False