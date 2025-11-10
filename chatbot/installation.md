# Installation Guide

## Prerequisites

### System Requirements
- Python 3.7 or higher
- Operating System: Windows, macOS, or Linux
- Minimum 4GB RAM
- Network connectivity for remote scanning

### Required Dependencies
The cybersecurity research agent requires the following Python packages:
- `requests` - HTTP library for web requests
- `ssl` - SSL/TLS support
- `socket` - Network communication
- `threading` - Concurrent operations
- `json` - Configuration and data handling
- `pathlib` - Path handling
- `datetime` - Time operations

## Installation Methods

### Method 1: Direct Installation

1. **Clone the repository** (if using Git)
   ```bash
   git clone <repository-url>
   cd ninjutsu-agent
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**
   ```bash
   python -c "import core.agent; print('Installation successful')"
   ```

### Method 2: Manual Setup

1. **Create project directory**
   ```bash
   mkdir ninjutsu-agent
   cd ninjutsu-agent
   ```

2. **Copy all project files** to the directory

3. **Install required packages**
   ```bash
   pip install requests
   ```

4. **Test basic functionality**
   ```bash
   python -m tests.test_security_agent
   ```

## Project Structure

After installation, your directory should look like this:
```
ninjutsu-agent/
├── core/
│   └── agent.py                 # Main agent core
├── modules/
│   ├── reconnaissance.py        # Reconnaissance module
│   ├── vulnerability_scanner.py # Vulnerability scanning
│   └── testing_framework.py     # Security testing framework
├── utils/
│   ├── logger.py               # Security logging
│   └── config.py               # Configuration management
├── tests/
│   └── test_security_agent.py  # Test suite
├── config/
│   └── config.json             # Default configuration
├── logs/                       # Log files directory
├── output/                     # Results output directory
└── docs/                       # Documentation
```

## Configuration Setup

### Initial Configuration

1. **Copy the default configuration**
   ```bash
   cp config/config.json config/local_config.json
   ```

2. **Edit configuration settings**
   ```bash
   # Edit config/local_config.json with your settings
   ```

3. **Set authorization** (IMPORTANT)
   ```json
   {
     "authorization": {
       "authorized": true,        // REQUIRED: Set to true to enable
       "user": "your_username",   // Your name/identifier
       "scope": "authorized_testing",
       "require_confirmation": true
     }
   }
   ```

### Security Configuration

1. **Configure allowed targets**
   ```json
   {
     "security": {
       "allowed_targets": [
         "127.0.0.1",      // Your local machine
         "localhost",
         "192.168.1.100"   // Authorized test network
       ],
       "blocked_targets": [
         "8.8.8.8",
         "google.com"
       ]
     }
   }
   ```

2. **Set rate limits**
   ```json
   {
     "core": {
       "max_workers": 4,
       "rate_limit": 10
     },
     "reconnaissance": {
       "rate_limit": 5
     },
     "vulnerability_scanning": {
       "rate_limit": 3
     }
   }
   ```

## Verification

### Test Installation

1. **Run the test suite**
   ```bash
   python -m tests.test_security_agent
   ```

2. **Test basic functionality**
   ```python
   from core.agent import SecurityAgent
   from utils.config import SecurityConfig
   
   # Initialize with proper configuration
   config = SecurityConfig("config/local_config.json")
   agent = SecurityAgent()
   
   # Test configuration
   print(f"Authorized: {config.is_authorized()}")
   print(f"Allowed targets: {config.get_allowed_targets()}")
   ```

3. **Test individual modules**
   ```bash
   # Test reconnaissance module
   python -c "
   from modules.reconnaissance import ReconnaissanceModule
   from utils.config import SecurityConfig
   from utils.logger import SecurityLogger
   
   config = SecurityConfig()
   logger = SecurityLogger()
   recon = ReconnaissanceModule(config, logger)
   print('Reconnaissance module loaded successfully')
   "
   ```

## Troubleshooting

### Common Issues

1. **Import Errors**
   ```bash
   # Ensure Python path is correct
   export PYTHONPATH="${PYTHONPATH}:$(pwd)"
   ```

2. **Permission Errors**
   ```bash
   # Check file permissions
   chmod +x scripts/*.py
   ```

3. **Network Issues**
   ```bash
   # Test network connectivity
   ping 127.0.0.1
   ```

4. **Configuration Issues**
   ```python
   # Validate configuration
   from utils.config import SecurityConfig
   config = SecurityConfig("config/config.json")
   print(config._config)  # Check loaded config
   ```

### Logs and Debugging

1. **Check log files**
   ```bash
   tail -f logs/security_agent.log
   tail -f logs/security_audit.log
   ```

2. **Enable debug logging**
   ```json
   {
     "logging": {
       "level": "DEBUG"
     }
   }
   ```

3. **Test with verbose output**
   ```bash
   python -c "
   import logging
   logging.basicConfig(level=logging.DEBUG)
   # Your test code here
   "
   ```

## Next Steps

After successful installation:

1. **Read the Usage Guide** (`docs/usage.md`)
2. **Review Security Guidelines** (`docs/security.md`)
3. **Configure your targets** (see `docs/configuration.md`)
4. **Run your first scan** (see examples in `docs/usage.md`)

## Support

If you encounter issues:

1. Check the logs in `logs/`
2. Verify your configuration
3. Ensure you have proper authorization
4. Review the test suite for examples
5. Check the troubleshooting section above

## Security Reminder

⚠️ **IMPORTANT**: This tool is for authorized security testing only. Always:
- Obtain proper written authorization
- Only test systems you own or have explicit permission to test
- Follow responsible disclosure practices
- Comply with all applicable laws and regulations