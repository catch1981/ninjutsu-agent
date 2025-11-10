# 🔐 Ninjutsu Agent - Internet-Accessible Cybersecurity Research Tool

A comprehensive cybersecurity research agent with internet-accessible mobile interface, designed for authorized security testing and educational purposes.

![Ninjutsu Agent](https://img.shields.io/badge/Ninjutsu-Agent-v1.0-blue)
![Python](https://img.shields.io/badge/Python-3.7+-green)
![Mobile](https://img.shields.io/badge/Mobile-Ready-orange)
![Internet](https://img.shields.io/badge/Internet-Accessible-red)

## 🎯 Overview

The Ninjutsu Agent is a sophisticated cybersecurity testing platform that provides:

- **Internet-Accessible Interface**: Use from any device via web browser
- **Mobile-Optimized**: Voice commands, image upload, and touch-friendly interface
- **Multimodal Input**: Text, voice, and image analysis capabilities
- **Comprehensive Testing**: Reconnaissance, vulnerability assessment, and security testing
- **Session Management**: Persistent conversations and scan results
- **Real-time Updates**: Live progress and notifications

## ⚡ Quick Start

### 1. Installation
```bash
# Clone the repository
git clone <repository-url>
cd ninjutsu-agent

# Install dependencies
pip install -r requirements.txt
```

### 2. Internet Deployment
```bash
# Start the internet-accessible agent
python deploy.py internet
```

### 3. Mobile Access Setup
```bash
# In a new terminal, set up internet tunnel
# Option A: ngrok (recommended)
ngrok http 5000

# Option B: Cloudflare Tunnel
cloudflared tunnel --url http://localhost:5000
```

### 4. Access from Phone
- Open the HTTPS URL from the tunnel output
- Works on iOS and Android browsers
- Full voice and image support

## 📱 Mobile Interface Features

### Voice Commands
- "Quick scan localhost"
- "Check vulnerabilities on 127.0.0.1"
- "Reconnaissance on my network"
- "Help" - Get assistance
- "Status" - Check agent status

### Image Upload
- **Network Diagrams**: Upload for automatic target identification
- **Error Screenshots**: Analyze for security issues
- **Certificates**: SSL/TLS analysis from screenshots
- **Interface Analysis**: UI vulnerability assessment

### Text Commands
- Natural language processing
- Intelligent target detection
- Context-aware responses
- Real-time scan progress

## 🛡️ Cybersecurity Capabilities

### Reconnaissance Module
- **Host Discovery**: Network topology mapping
- **Port Scanning**: Service enumeration
- **Service Detection**: Version fingerprinting
- **OS Detection**: Operating system identification
- **Network Analysis**: Traffic pattern analysis

### Vulnerability Scanner
- **Security Headers**: Missing protection analysis
- **SSL/TLS**: Certificate and protocol assessment
- **Web Vulnerabilities**: XSS, SQL injection, CSRF testing
- **Configuration Issues**: Security misconfigurations
- **CVE Checking**: Known vulnerability identification

### Testing Framework
- **Authentication**: Bypass and validation testing
- **Input Validation**: Injection attack testing
- **Session Management**: Token and session security
- **Access Control**: Authorization testing
- **Rate Limiting**: DoS protection validation

## 🔒 Safety & Ethics

### Authorization Required
⚠️ **IMPORTANT**: This tool requires explicit authorization before use.

Update `config/config.json`:
```json
{
  "authorization": {
    "authorized": true,
    "user": "your-name",
    "scope": "educational-testing"
  }
}
```

### Ethical Guidelines
- ✅ **Authorized Systems Only**: Only test systems you own or have explicit permission
- ✅ **Educational Purpose**: Designed for learning and authorized security research
- ✅ **Responsible Disclosure**: Report vulnerabilities ethically
- ✅ **Privacy Respect**: Protect sensitive data and user privacy
- ✅ **Legal Compliance**: Follow all applicable laws and regulations

### Built-in Safeguards
- **Rate Limiting**: Prevents abuse and resource exhaustion
- **Audit Logging**: Complete activity tracking
- **Session Management**: Secure user session handling
- **Safe Mode**: Non-destructive testing by default

## 🏗️ Architecture

### Core Components
```
ninjutsu-agent/
├── core/                 # Main agent engine and orchestration
│   └── agent.py         # Primary security agent
├── modules/              # Specialized security testing modules
│   ├── reconnaissance.py  # Network discovery and mapping
│   ├── vulnerability_scanner.py  # Security assessment
│   └── testing_framework.py     # Security validation tests
├── utils/               # Utility modules
│   ├── logger.py        # Security-focused logging
│   └── config.py        # Configuration management
├── tests/               # Comprehensive test suite
│   └── test_security_agent.py  # Unit and integration tests
├── docs/                # Documentation
│   ├── installation.md  # Setup instructions
│   └── usage.md         # Usage guide
├── internet_agent.py    # Web interface with multimodal support
├── deploy.py           # Deployment automation
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Design Principles
- **Modular Architecture**: Clean separation of concerns
- **Security-First**: Built-in authorization and audit trails
- **Mobile-Optimized**: Touch-friendly, voice-enabled interface
- **Internet-Ready**: Cloud deployment and tunnel support
- **Educational Focus**: Learning-oriented design and documentation

## 📊 Features Matrix

| Feature | Status | Description |
|---------|--------|-------------|
| **Reconnaissance** | ✅ Complete | Network discovery, port scanning, service detection |
| **Vulnerability Scanning** | ✅ Complete | Security assessment, CVE checking, configuration analysis |
| **Security Testing** | ✅ Complete | Authentication, input validation, session management |
| **Mobile Interface** | ✅ Complete | Responsive design, touch optimization |
| **Voice Input** | ✅ Complete | Speech recognition, natural language processing |
| **Image Analysis** | ✅ Complete | Network diagrams, screenshots, certificate analysis |
| **Session Management** | ✅ Complete | Persistent conversations, context tracking |
| **Real-time Updates** | ✅ Complete | Live progress, typing indicators, notifications |
| **Internet Access** | ✅ Complete | Cloud deployment, tunnel support |
| **Audit Logging** | ✅ Complete | Security logging, activity tracking |
| **Rate Limiting** | ✅ Complete | Abuse prevention, resource protection |
| **Authorization** | ✅ Complete | Permission validation, ethical boundaries |

## 🎓 Educational Use Cases

### Cybersecurity Students
- **Network Security**: Hands-on experience with reconnaissance techniques
- **Web Security**: Learn vulnerability assessment methodologies
- **Mobile Development**: Web interface development with multimodal input
- **Cloud Computing**: Internet deployment and tunnel configuration

### Security Professionals
- **Authorized Testing**: Controlled environment for skill development
- **Tool Development**: Reference implementation of security testing
- **Mobile Interface**: Modern web application development
- **Session Management**: Real-time web application architecture

### Security Teams
- **Training Platform**: Safe environment for team education
- **Methodology Testing**: Validate security testing approaches
- **Tool Evaluation**: Compare different testing techniques
- **Process Development**: Establish security testing workflows

## 🔧 Configuration

### Environment Setup
```bash
# Set development mode
export NINJUTSU_MODE=development

# Configure logging level
export NINJUTSU_LOG_LEVEL=INFO

# Set maximum concurrent scans
export NINJUTSU_MAX_WORKERS=4
```

### Security Configuration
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
    "audit_log": true
  },
  "security": {
    "allowed_targets": [],
    "blocked_targets": ["127.0.0.1", "::1"],
    "max_scan_duration": 3600,
    "require_https": true
  }
}
```

## 📈 Usage Examples

### Basic Reconnaissance
```bash
# Mobile voice command
"Quick scan localhost"
"Reconnaissance on 192.168.1.1"
"Find open ports on my network"
```

### Vulnerability Assessment
```bash
# Text input
"Scan 127.0.0.1 for vulnerabilities"
"Check if localhost is secure"
"Assess security of example.com"
```

### Image Analysis
```bash
# Upload network diagram
"Analyze this network for security issues"
"Check this error screenshot"
"Review this SSL certificate"
```

### Session Management
```bash
# Status commands
"What is the current status?"
"Show me previous scans"
"Clear the conversation"
```

## 🚀 Deployment Options

### Local Development
```bash
python deploy.py local
# Command-line interface
```

### Internet Access
```bash
python deploy.py internet
# Web interface with mobile optimization
```

### Production Deployment
```bash
# Using gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 internet_agent:app

# Using Docker
docker build -t ninjutsu-agent .
docker run -p 5000:5000 ninjutsu-agent
```

## 📝 API Reference

### Web Interface Endpoints
- `GET /` - Mobile-optimized interface
- `POST /mobile_chat` - Multimodal message processing
- `GET /status` - Agent status and session information

### Programmatic Interface
```python
from core.agent import SecurityAgent

# Initialize agent
agent = SecurityAgent()
agent.start()

# Run reconnaissance
results = agent.run_reconnaissance("127.0.0.1", methods=['port_scan'])

# Vulnerability assessment
vulns = agent.run_vulnerability_scan("127.0.0.1", scan_type="comprehensive")

# Security testing
tests = agent.run_security_test("input_validation", "127.0.0.1")
```

## 🧪 Testing

### Unit Tests
```bash
# Run test suite
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=core --cov=modules
```

### Integration Tests
```bash
# Test web interface
python -m pytest tests/test_integration.py

# Test mobile compatibility
python -m pytest tests/test_mobile.py
```

### Load Testing
```bash
# Test concurrent users
ab -n 1000 -c 10 http://localhost:5000/

# Test voice recognition
python tests/test_voice.py
```

## 🔍 Monitoring

### Log Files
- `logs/security_agent.log` - Main application logs
- `logs/security_audit.log` - Audit trail
- `logs/access.log` - Web interface access logs

### Metrics
- Active sessions
- Scan success/failure rates
- Response times
- Resource utilization

### Health Checks
```bash
# Check agent status
curl http://localhost:5000/status

# Monitor logs
tail -f logs/security_agent.log
```

## 🤝 Contributing

### Development Setup
```bash
# Clone repository
git clone <repository-url>
cd ninjutsu-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Install development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### Code Standards
- **Python**: Follow PEP 8 style guidelines
- **Testing**: Minimum 80% test coverage
- **Documentation**: Docstrings for all public functions
- **Security**: Security review for all new features

### Submitting Changes
1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📜 License

This project is licensed under the Educational Use License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

**IMPORTANT**: This tool is designed for educational purposes and authorized security testing only. Users are solely responsible for ensuring they have proper authorization before conducting any security testing. The developers assume no liability for misuse of this tool.

### Legal Notice
- Use only on systems you own or have explicit written permission to test
- Follow responsible disclosure practices for any vulnerabilities found
- Comply with all applicable local, state, and federal laws
- Respect privacy and data protection requirements

## 📞 Support

### Documentation
- [Installation Guide](docs/installation.md) - Detailed setup instructions
- [Usage Guide](docs/usage.md) - Comprehensive usage examples
- [API Reference](docs/api.md) - Programmatic interface documentation

### Community
- **Issues**: Report bugs and request features
- **Discussions**: Community support and usage examples
- **Wiki**: Additional documentation and tutorials

### Security
- **Vulnerabilities**: Report security issues privately
- **Updates**: Subscribe to security advisories
- **Compliance**: Review ethical guidelines regularly

## 🎯 Roadmap

### Upcoming Features
- [ ] **AI Integration**: Machine learning for vulnerability detection
- [ ] **Multi-language Support**: Internationalization
- [ ] **Plugin System**: Extensible architecture
- [ ] **Advanced Analytics**: Detailed reporting and metrics
- [ ] **Team Collaboration**: Multi-user session management
- [ ] **Mobile App**: Native iOS and Android applications

### Long-term Goals
- [ ] **Enterprise Features**: Role-based access control
- [ ] **Compliance Reporting**: Regulatory compliance tools
- [ ] **Integration APIs**: Third-party tool integration
- [ ] **Cloud Deployment**: Fully managed service
- [ ] **Training Platform**: Integrated learning modules

---

**🔐 Ninjutsu Agent v1.0** - Empowering cybersecurity education through accessible, internet-enabled security testing tools.

*For educational use only. Always ensure proper authorization before testing.*