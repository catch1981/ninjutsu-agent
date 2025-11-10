"""
Ninjutsu Agent - Simple Setup Script

This script automatically sets up the cybersecurity research agent
for authorized testing. It handles all the technical details for you.
"""

import os
import sys
import json
import subprocess
from pathlib import Path

def print_banner():
    print("=" * 60)
    print("🔐 NINJUTSU AGENT - SIMPLE SETUP")
    print("=" * 60)
    print("This tool is for authorized security testing only.")
    print("Please ensure you have proper permission before proceeding.")
    print("=" * 60)
    print()

def check_authorization():
    print("Step 1: Setting up authorization...")
    print()
    
    print("Do you have written permission to test the target systems?")
    print("1. Yes - I have written permission")
    print("2. No - I need to get permission first")
    
    while True:
        choice = input("\nEnter your choice (1 or 2): ").strip()
        if choice in ['1', '2']:
            return choice == '1'
        print("Please enter 1 or 2")

def get_user_info():
    print("\nStep 2: Getting your information...")
    print()
    
    # Get user name
    name = input("Enter your name: ").strip()
    while not name:
        print("Name cannot be empty!")
        name = input("Enter your name: ").strip()
    
    # Get scope
    print("\nWhat is the purpose of your testing?")
    print("1. Academic research")
    print("2. Professional security testing")
    print("3. Bug bounty program")
    print("4. Training/Educational")
    print("5. Other authorized testing")
    
    scope_map = {
        '1': 'academic_research',
        '2': 'professional_testing', 
        '3': 'bug_bounty',
        '4': 'educational',
        '5': 'authorized_testing'
    }
    
    while True:
        choice = input("\nEnter choice (1-5): ").strip()
        if choice in scope_map:
            return name, scope_map[choice]
        print("Please enter a number between 1 and 5")

def get_targets():
    print("\nStep 3: Setting up target systems...")
    print()
    print("What systems do you want to test? (Enter addresses one per line)")
    print("Examples: 127.0.0.1, localhost, 192.168.1.100")
    print("Press Enter on empty line when done")
    print()
    
    targets = []
    while True:
        target = input("Target address: ").strip()
        if not target:
            break
        targets.append(target)
    
    if not targets:
        targets = ["127.0.0.1", "localhost"]  # Default to localhost only
    
    return targets

def create_config(user_name, scope, targets, authorized):
    print(f"\nStep 4: Creating configuration...")
    
    config = {
        "core": {
            "max_workers": 4,
            "timeout": 300,
            "rate_limit": 10
        },
        "logging": {
            "level": "INFO",
            "file": "logs/security_agent.log",
            "audit_log": True,
            "max_file_size": 10485760,
            "backup_count": 5
        },
        "authorization": {
            "authorized": authorized,
            "user": user_name,
            "scope": scope,
            "require_confirmation": True
        },
        "reconnaissance": {
            "enabled": True,
            "methods": ["port_scan", "service_detection", "os_detection"],
            "timeout": 30,
            "max_targets": 100,
            "rate_limit": 5
        },
        "vulnerability_scanning": {
            "enabled": True,
            "scan_types": ["port_based", "service_based", "config_check"],
            "timeout": 60,
            "max_concurrent": 5,
            "severity_threshold": "medium"
        },
        "testing_framework": {
            "enabled": True,
            "test_types": ["auth_bypass", "input_validation", "session_management"],
            "timeout": 45,
            "safe_mode": True
        },
        "security": {
            "allowed_targets": targets,
            "blocked_targets": ["8.8.8.8", "google.com"],
            "max_scan_duration": 3600,
            "require_https": True
        },
        "output": {
            "format": "json",
            "directory": "output",
            "include_timestamps": True,
            "anonymize_logs": True
        }
    }
    
    # Create necessary directories
    os.makedirs("config", exist_ok=True)
    os.makedirs("logs", exist_ok=True) 
    os.makedirs("output", exist_ok=True)
    
    # Save configuration
    with open("config/config.json", "w") as f:
        json.dump(config, f, indent=2)
    
    print("✅ Configuration file created: config/config.json")

def create_main_script():
    print("\nStep 5: Creating simple main script...")
    
    main_script = '''#!/usr/bin/env python3
"""
Ninjutsu Agent - Simple Security Testing Tool
"""

import sys
import os
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

def show_menu():
    print("\\n" + "="*50)
    print("🔐 NINJUTSU AGENT - SECURITY TESTING MENU")
    print("="*50)
    print("What would you like to do?")
    print()
    print("1. Quick Security Scan (recommended for beginners)")
    print("2. Reconnaissance (find services and information)")
    print("3. Vulnerability Assessment (check for security issues)")
    print("4. Security Testing (test specific security features)")
    print("5. View Previous Results")
    print("6. Help & Documentation")
    print("7. Exit")
    print()

def run_quick_scan():
    print("\\n🚀 Running Quick Security Scan...")
    print("This will perform basic reconnaissance and vulnerability checks.")
    print()
    
    # Simple implementation
    try:
        from core.agent import SecurityAgent
        
        agent = SecurityAgent()
        if not agent.start():
            print("❌ Failed to start agent. Check configuration.")
            return
        
        target = input("Enter target address (default: 127.0.0.1): ").strip() or "127.0.0.1"
        
        print(f"\\nScanning {target}...")
        
        # Run basic scan
        recon_results = agent.run_reconnaissance(target)
        vuln_results = agent.run_vulnerability_scan(target, "quick")
        
        print("\\n📊 SCAN RESULTS:")
        print(f"✅ Services found: {len(recon_results.get('results', {}).get('services', []))}")
        print(f"⚠️  Vulnerabilities: {vuln_results.get('summary', {}).get('total_vulnerabilities', 0)}")
        print(f"🎯 Risk score: {vuln_results.get('risk_score', 0):.1f}/10")
        
        # Save results
        output_file = f"output/quick_scan_{target.replace('.', '_')}.json"
        agent.export_results({
            'reconnaissance': recon_results,
            'vulnerabilities': vuln_results
        }, output_file)
        
        print(f"\\n💾 Results saved to: {output_file}")
        
        agent.stop()
        
    except Exception as e:
        print(f"❌ Error during scan: {e}")
        print("Check that the agent is properly configured.")

def run_reconnaissance():
    print("\\n🔍 Running Reconnaissance...")
    print("This will gather information about the target system.")
    print()
    
    target = input("Enter target address: ").strip()
    if not target:
        print("❌ Target address required!")
        return
    
    try:
        from modules.reconnaissance import ReconnaissanceModule
        from utils.config import SecurityConfig
        from utils.logger import SecurityLogger
        
        config = SecurityConfig()
        logger = SecurityLogger()
        recon = ReconnaissanceModule(config, logger)
        
        results = recon.run_scan(target)
        
        print(f"\\n📋 RECONNAISSANCE RESULTS:")
        if 'host_scan' in results['results']:
            host_info = results['results']['host_scan']
            print(f"✅ Host status: {'Online' if host_info.get('host_status', {}).get('alive') else 'Offline'}")
            services = host_info.get('services', [])
            print(f"🔧 Open services: {len(services)}")
            for service in services[:5]:  # Show first 5
                print(f"   - Port {service['port']}: {service['service']}")
        
        if 'network_scan' in results['results']:
            network_info = results['results']['network_scan']
            print(f"🌐 Network scan: {network_info.get('scan_details', {}).get('active_hosts', 0)} active hosts")
        
    except Exception as e:
        print(f"❌ Error during reconnaissance: {e}")

def run_vulnerability_scan():
    print("\\n🛡️  Running Vulnerability Assessment...")
    print("This will check for common security vulnerabilities.")
    print()
    
    target = input("Enter target address: ").strip()
    if not target:
        print("❌ Target address required!")
        return
    
    scan_type = input("Scan type (quick/comprehensive, default: quick): ").strip() or "quick"
    
    try:
        from modules.vulnerability_scanner import VulnerabilityScanner
        from utils.config import SecurityConfig
        from utils.logger import SecurityLogger
        
        config = SecurityConfig()
        logger = SecurityLogger()
        scanner = VulnerabilityScanner(config, logger)
        
        results = scanner.run_scan(target, scan_type)
        
        print(f"\\n🚨 VULNERABILITY ASSESSMENT RESULTS:")
        summary = results.get('summary', {})
        print(f"📊 Total vulnerabilities: {summary.get('total_vulnerabilities', 0)}")
        print(f"🔴 Critical: {summary.get('critical', 0)}")
        print(f"🟠 High: {summary.get('high', 0)}")
        print(f"🟡 Medium: {summary.get('medium', 0)}")
        print(f"🟢 Low: {summary.get('low', 0)}")
        print(f"🎯 Overall risk: {results.get('risk_score', 0):.1f}/10")
        
        # Show top vulnerabilities
        vulnerabilities = results.get('vulnerabilities', [])
        if vulnerabilities:
            print("\\n🔍 TOP VULNERABILITIES:")
            for i, vuln in enumerate(vulnerabilities[:3], 1):
                print(f"{i}. {vuln['type']}: {vuln['description']}")
                print(f"   Severity: {vuln['severity']}")
                print(f"   Recommendation: {vuln['recommendation']}")
                print()
        
    except Exception as e:
        print(f"❌ Error during vulnerability scan: {e}")

def view_results():
    print("\\n📁 Previous Results")
    print("-" * 30)
    
    output_dir = Path("output")
    if not output_dir.exists():
        print("No results directory found.")
        return
    
    result_files = list(output_dir.glob("*.json"))
    if not result_files:
        print("No result files found.")
        return
    
    for i, file in enumerate(result_files, 1):
        print(f"{i}. {file.name}")
    
    try:
        choice = input("\\nEnter file number to view (or press Enter to go back): ").strip()
        if choice and choice.isdigit():
            index = int(choice) - 1
            if 0 <= index < len(result_files):
                with open(result_files[index], 'r') as f:
                    import json
                    data = json.load(f)
                    print(f"\\n📄 Contents of {result_files[index].name}:")
                    print(json.dumps(data, indent=2)[:1000] + "..." if len(str(data)) > 1000 else json.dumps(data, indent=2))
    except Exception as e:
        print(f"Error reading file: {e}")

def show_help():
    print("\\n📚 HELP & DOCUMENTATION")
    print("=" * 50)
    print("Quick Security Scan: Best for beginners - runs basic checks")
    print("Reconnaissance: Discovers services and system information")
    print("Vulnerability Assessment: Finds security weaknesses")
    print("Security Testing: Tests specific security features")
    print()
    print("📖 Documentation files:")
    print("- README.md: Main overview")
    print("- installation.md: Setup instructions")
    print("- usage.md: Detailed usage guide")
    print("- ethical_guidelines.md: Important ethical guidelines")
    print()
    print("⚠️  IMPORTANT: Only use on systems you have permission to test!")

def main():
    """Main menu loop"""
    print_banner()
    
    while True:
        show_menu()
        
        try:
            choice = input("Enter your choice (1-7): ").strip()
            
            if choice == '1':
                run_quick_scan()
            elif choice == '2':
                run_reconnaissance()
            elif choice == '3':
                run_vulnerability_scan()
            elif choice == '4':
                print("\\n🔬 Security Testing")
                print("This feature tests specific security features.")
                print("Currently under development - check back soon!")
            elif choice == '5':
                view_results()
            elif choice == '6':
                show_help()
            elif choice == '7':
                print("\\n👋 Goodbye! Stay secure!")
                break
            else:
                print("❌ Please enter a number between 1 and 7")
        
        except KeyboardInterrupt:
            print("\\n\\n👋 Goodbye! Stay secure!")
            break
        except Exception as e:
            print(f"\\n❌ An error occurred: {e}")
            print("Please check your configuration and try again.")

if __name__ == "__main__":
    main()
'''
    
    with open("main.py", "w") as f:
        f.write(main_script)
    
    print("✅ Main script created: main.py")
    
    # Make it executable on Unix systems
    try:
        os.chmod("main.py", 0o755)
    except:
        pass  # Windows doesn't need this

def show_completion_summary(user_name, scope, targets, authorized):
    print("\n" + "="*60)
    print("🎉 SETUP COMPLETE!")
    print("="*60)
    print()
    print("Your Ninjutsu Agent is now configured and ready to use!")
    print()
    print("📋 Summary:")
    print(f"   User: {user_name}")
    print(f"   Scope: {scope}")
    print(f"   Authorized: {'Yes' if authorized else 'No'}")
    print(f"   Targets: {', '.join(targets)}")
    print()
    print("🚀 To get started:")
    print("   1. Run: python main.py")
    print("   2. Choose 'Quick Security Scan' for your first test")
    print()
    print("📖 Documentation:")
    print("   - README.md: Overview")
    print("   - ethical_guidelines.md: Important ethical guidelines")
    print("   - usage.md: Detailed usage guide")
    print()
    print("⚠️  REMEMBER: Only test systems you have permission to test!")
    print("="*60)

def main():
    """Main setup function"""
    print_banner()
    
    # Check authorization
    authorized = check_authorization()
    if not authorized:
        print("\n❌ SETUP STOPPED")
        print("You must have written permission before using this tool.")
        print("Please obtain authorization and run setup again.")
        return
    
    # Get user information
    user_name, scope = get_user_info()
    
    # Get targets
    targets = get_targets()
    
    # Create configuration
    create_config(user_name, scope, targets, authorized)
    
    # Create main script
    create_main_script()
    
    # Show completion summary
    show_completion_summary(user_name, scope, targets, authorized)

if __name__ == "__main__":
    main()