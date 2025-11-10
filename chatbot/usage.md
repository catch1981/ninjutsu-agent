# Usage Guide

## Getting Started

### Quick Start Example

```python
from core.agent import SecurityAgent
from utils.config import SecurityConfig

# Initialize the security agent
agent = SecurityAgent()

# Start the agent
agent.start()

# Run reconnaissance on localhost
print("Running reconnaissance...")
recon_results = agent.run_reconnaissance("127.0.0.1")
print(f"Found {len(recon_results.get('results', {}).get('services', []))} services")

# Run vulnerability scan
print("Running vulnerability scan...")
vuln_results = agent.run_vulnerability_scan("127.0.0.1")
print(f"Found {vuln_results.get('summary', {}).get('total_vulnerabilities', 0)} vulnerabilities")

# Run security tests
print("Running security tests...")
test_results = agent.run_security_test("input_validation", "127.0.0.1")
print(f"Tests performed: {test_results.get('results', {}).get('test_summary', {}).get('total_tests', 0)}")

# Stop the agent
agent.stop()
```

## Core Components

### 1. SecurityAgent

The main orchestrator class that coordinates all security operations.

#### Key Methods:
- `start()` - Start the agent
- `stop()` - Stop the agent
- `run_reconnaissance(target, methods=None)` - Perform reconnaissance
- `run_vulnerability_scan(target, scan_type="comprehensive")` - Vulnerability scanning
- `run_security_test(test_type, target, **kwargs)` - Security testing
- `get_status()` - Get current agent status
- `export_results(results, output_file)` - Export results to file

### 2. ReconnaissanceModule

Handles information gathering and target analysis.

#### Reconnaissance Methods:
- `host_discovery` - Detect live hosts on network
- `port_scan` - Scan for open ports
- `service_detection` - Identify running services
- `os_detection` - Attempt OS fingerprinting
- `network_scan` - Scan network ranges

#### Example Usage:
```python
from modules.reconnaissance import ReconnaissanceModule
from utils.config import SecurityConfig
from utils.logger import SecurityLogger

config = SecurityConfig()
logger = SecurityLogger()
recon = ReconnaissanceModule(config, logger)

# Run specific reconnaissance methods
methods = ["host_discovery", "port_scan", "service_detection"]
results = recon.run_scan("192.168.1.0/24", methods)

# Check results
if 'network_scan' in results['results']:
    active_hosts = results['results']['network_scan']['active_hosts']
    print(f"Found {len(active_hosts)} active hosts")
```

### 3. VulnerabilityScanner

Performs vulnerability assessment and security analysis.

#### Scan Types:
- `quick` - Fast scanning with basic checks
- `comprehensive` - Full vulnerability assessment
- `targeted` - Focused scanning based on discovered services

#### Vulnerability Categories:
- Missing security headers
- Weak SSL/TLS configurations
- Directory listing enabled
- Accessible sensitive files
- Common web vulnerabilities (SQL injection, XSS)
- Network service weaknesses

#### Example Usage:
```python
from modules.vulnerability_scanner import VulnerabilityScanner
from utils.config import SecurityConfig
from utils.logger import SecurityLogger

config = SecurityConfig()
logger = SecurityLogger()
scanner = VulnerabilityScanner(config, logger)

# Run comprehensive vulnerability scan
results = scanner.run_scan("https://example.com", "comprehensive")

# Analyze results
vulnerabilities = results['vulnerabilities']
risk_score = results['risk_score']

print(f"Risk Score: {risk_score:.2f}")
print(f"Total Vulnerabilities: {len(vulnerabilities)}")

for vuln in vulnerabilities:
    print(f"- {vuln['type']}: {vuln['description']} (Severity: {vuln['severity']})")
```

### 4. TestingFramework

Provides controlled security testing capabilities.

#### Available Test Types:
- `auth_bypass` - Authentication bypass testing
- `input_validation` - Input validation testing
- `session_management` - Session security testing
- `csrf_protection` - CSRF protection testing
- `xss_protection` - XSS protection testing
- `sql_injection` - SQL injection testing
- `file_upload` - File upload security testing
- `rate_limiting` - Rate limiting testing

#### Example Usage:
```python
from modules.testing_framework import TestingFramework
from utils.config import SecurityConfig
from utils.logger import SecurityLogger

config = SecurityConfig()
logger = SecurityLogger()
tester = TestingFramework(config, logger)

# Run input validation tests
results = tester.run_test("input_validation", "https://example.com")

# Check test results
test_summary = results['results']['test_summary']
vulnerabilities = results['results']['vulnerabilities_found']

print(f"Tests performed: {test_summary['total_tests']}")
print(f"Passed: {test_summary['passed']}")
print(f"Failed: {test_summary['failed']}")
print(f"Recommendations: {results['recommendations']}")
```

## Configuration Management

### Configuration File Structure

```json
{
  "core": {
    "max_workers": 4,
    "timeout": 300,
    "rate_limit": 10
  },
  "logging": {
    "level": "INFO",
    "file": "logs/security_agent.log",
    "audit_log": true,
    "max_file_size": 10485760,
    "backup_count": 5
  },
  "authorization": {
    "authorized": true,
    "user": "your_username",
    "scope": "authorized_testing",
    "require_confirmation": true
  },
  "reconnaissance": {
    "enabled": true,
    "methods": ["port_scan", "service_detection", "os_detection"],
    "timeout": 30,
    "max_targets": 100,
    "rate_limit": 5
  },
  "vulnerability_scanning": {
    "enabled": true,
    "scan_types": ["port_based", "service_based", "config_check"],
    "timeout": 60,
    "max_concurrent": 5,
    "severity_threshold": "medium"
  },
  "testing_framework": {
    "enabled": true,
    "test_types": ["auth_bypass", "input_validation", "session_management"],
    "timeout": 45,
    "safe_mode": true
  },
  "security": {
    "allowed_targets": ["127.0.0.1", "localhost"],
    "blocked_targets": ["8.8.8.8"],
    "max_scan_duration": 3600,
    "require_https": true
  },
  "output": {
    "format": "json",
    "directory": "output",
    "include_timestamps": true,
    "anonymize_logs": true
  }
}
```

### Dynamic Configuration

```python
from utils.config import SecurityConfig

# Load configuration
config = SecurityConfig("custom_config.json")

# Modify configuration
config.set("core.max_workers", 8)
config.set("logging.level", "DEBUG")

# Add allowed target
targets = config.get_allowed_targets()
targets.append("192.168.1.100")
config.set("security.allowed_targets", targets)

# Check if target is allowed
if config.is_target_allowed("192.168.1.100"):
    print("Target is authorized for testing")
```

## Advanced Usage

### Custom Reconnaissance Modules

```python
class CustomReconModule(ReconnaissanceModule):
    def __init__(self, config, logger):
        super().__init__(config, logger)
        # Add custom reconnaissance methods
    
    def _custom_scan(self, target):
        # Implement custom scanning logic
        results = {
            'target': target,
            'custom_findings': [],
            'status': 'completed'
        }
        
        # Your custom scanning code here
        
        return results
```

### Custom Vulnerability Checks

```python
class CustomVulnScanner(VulnerabilityScanner):
    def __init__(self, config, logger):
        super().__init__(config, logger)
        # Add custom vulnerability checks
    
    def _check_custom_vulnerability(self, target):
        # Implement custom vulnerability check
        vulnerabilities = []
        
        # Your custom vulnerability detection code here
        
        return vulnerabilities
```

### Batch Operations

```python
# Scan multiple targets
targets = ["192.168.1.1", "192.168.1.10", "192.168.1.100"]
results = {}

for target in targets:
    try:
        print(f"Scanning {target}...")
        
        # Run reconnaissance
        recon_results = agent.run_reconnaissance(target)
        
        # Run vulnerability scan
        vuln_results = agent.run_vulnerability_scan(target, "quick")
        
        # Store results
        results[target] = {
            'reconnaissance': recon_results,
            'vulnerabilities': vuln_results
        }
        
    except Exception as e:
        print(f"Error scanning {target}: {e}")
        results[target] = {'error': str(e)}

# Export all results
agent.export_results(results, "batch_scan_results.json")
```

## Error Handling

### Best Practices

```python
from core.agent import SecurityAgent

agent = SecurityAgent()

try:
    agent.start()
    
    # Run operations
    results = agent.run_reconnaissance("127.0.0.1")
    
except PermissionError as e:
    print(f"Authorization error: {e}")
    print("Please check your configuration and authorization settings")
    
except RuntimeError as e:
    print(f"Runtime error: {e}")
    print("This may be due to rate limiting or network issues")
    
except Exception as e:
    print(f"Unexpected error: {e}")
    print("Check logs for more details")
    
finally:
    agent.stop()
```

### Logging and Monitoring

```python
# Check agent status
status = agent.get_status()
print(f"Agent running: {status['is_running']}")
print(f"Tasks completed: {status['tasks_completed']}")
print(f"Tasks failed: {status['tasks_failed']}")
print(f"Current task: {status['current_task']}")
print(f"Uptime: {status['uptime']}")

# Review logs
with open("logs/security_agent.log", "r") as f:
    log_content = f.read()
    print("Recent log entries:", log_content[-1000:])  # Last 1000 characters
```

## Performance Optimization

### Rate Limiting

Configure appropriate rate limits to avoid overwhelming targets:

```json
{
  "reconnaissance": {
    "rate_limit": 3,      // 3 requests per minute
    "timeout": 30
  },
  "vulnerability_scanning": {
    "rate_limit": 2,      // 2 requests per minute
    "timeout": 60
  }
}
```

### Thread Management

```python
# Configure thread pool size
config.set("core.max_workers", 8)  # Adjust based on your system

# Monitor thread usage
status = agent.get_status()
print(f"Max workers: {config.get('core.max_workers')}")
```

### Network Optimization

```python
# Configure timeouts
config.set("core.timeout", 300)  # 5 minutes
config.set("reconnaissance.timeout", 30)
config.set("vulnerability_scanning.timeout", 60)
```

## Best Practices

1. **Always obtain proper authorization** before testing any target
2. **Use rate limiting** to avoid overwhelming target systems
3. **Log all activities** for audit and troubleshooting
4. **Test in safe mode** first, then enable more aggressive testing
5. **Use appropriate timeouts** to avoid hanging operations
6. **Export and backup** results regularly
7. **Follow responsible disclosure** for any vulnerabilities found
8. **Keep the tool updated** with the latest security checks

## Troubleshooting

### Common Issues

1. **Import Errors**
   ```python
   import sys
   sys.path.append('.')  # Add current directory to path
   ```

2. **Network Timeouts**
   ```python
   # Increase timeout values
   config.set("core.timeout", 600)
   ```

3. **Rate Limiting**
   ```python
   # Check rate limit configuration
   print(f"Recon rate limit: {config.get_rate_limit('reconnaissance')}")
   ```

4. **Authorization Issues**
   ```python
   # Verify authorization
   print(f"Authorized: {config.is_authorized()}")
   print(f"User: {config.get('authorization.user')}")
   print(f"Allowed targets: {config.get_allowed_targets()}")
   ```

### Getting Help

1. Check the logs: `logs/security_agent.log`
2. Run tests: `python -m tests.test_security_agent`
3. Enable debug logging in configuration
4. Review the configuration and authorization settings