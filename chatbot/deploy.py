"""
Ninjutsu Agent - Complete Deployment Package

A comprehensive cybersecurity research agent with internet-accessible mobile interface.
Ready for educational use with proper authorization and safety measures.
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = ['flask', 'requests']
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing dependencies: {', '.join(missing_packages)}")
        print("Install with: pip install " + " ".join(missing_packages))
        return False
    
    return True

def start_agent(mode='internet'):
    """Start the Ninjutsu Agent"""
    print("=" * 60)
    print("🔐 NINJUTSU AGENT - CYBERSECURITY RESEARCH TOOL")
    print("=" * 60)
    print("🌐 Internet-Accessible Mobile Interface")
    print("📱 Optimized for iOS and Android")
    print("🎤 Voice and Image Input Supported")
    print()
    
    # Check dependencies
    if not check_dependencies():
        return
    
    # Set up environment
    os.environ['NINJUTSU_MODE'] = mode
    
    try:
        if mode == 'internet':
            # Start internet-accessible version
            print("🚀 Starting Internet-Accessible Agent...")
            print("🔗 Access from any device with internet")
            print()
            
            # Import and run the internet agent
            from internet_agent import app
            print("✅ Agent initialized successfully")
            print("🌐 Server will start on http://localhost:5000")
            print("📱 Open on mobile: Use tunnel (ngrok/cloudflare)")
            print()
            print("Tunnel Setup:")
            print("• ngrok: ngrok http 5000")
            print("• cloudflare: cloudflared tunnel --url http://localhost:5000")
            print()
            
            # Start the server
            app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)
            
        else:
            # Start local version
            print("🖥️  Starting Local Agent...")
            from core.agent import SecurityAgent
            
            # Initialize agent
            agent = SecurityAgent()
            if agent.start():
                print("✅ Local agent started successfully")
                print("💡 Use the conversational interface for testing")
            else:
                print("❌ Failed to start agent")
                
    except Exception as e:
        print(f"❌ Error starting agent: {e}")
        print("Please check the installation and try again")

def show_usage():
    """Show usage instructions"""
    print("""
🔐 NINJUTSU AGENT USAGE GUIDE
=============================

🚀 QUICK START:
   python deploy.py internet    # Internet-accessible mobile interface
   python deploy.py local       # Local command-line interface

📱 MOBILE ACCESS:
   1. Start with: python deploy.py internet
   2. Set up tunnel: ngrok http 5000
   3. Open the HTTPS URL on your phone
   4. Enjoy voice, text, and image input!

💬 VOICE COMMANDS:
   • "Quick scan localhost"
   • "Check vulnerabilities on 127.0.0.1"
   • "Help" - Get assistance
   • "Status" - Check agent status

🖼️ IMAGE UPLOAD:
   • Upload network diagrams
   • Share error screenshots
   • Analyze security-relevant images

📊 FEATURES:
   ✅ Reconnaissance and information gathering
   ✅ Vulnerability assessment and scanning
   ✅ Security testing and validation
   ✅ Mobile-optimized interface
   ✅ Voice and image input
   ✅ Real-time results
   ✅ Session management

⚠️ IMPORTANT:
   • Only use on authorized systems
   • Educational purposes only
   • Follow responsible disclosure
   • Respect privacy and laws

🔒 AUTHORIZATION:
   Update config/config.json to enable authorized scanning:
   {
     "authorization": {
       "authorized": true,
       "user": "your-name",
       "scope": "educational-testing"
     }
   }

📞 SUPPORT:
   • Check logs/ directory for detailed logs
   • See docs/ for comprehensive documentation
   • Use --help for command-line options
""")

def main():
    """Main deployment function"""
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
        if mode in ['internet', 'local']:
            start_agent(mode)
        elif mode == '--help' or mode == 'help':
            show_usage()
        else:
            print(f"❌ Unknown mode: {mode}")
            print("Use: python deploy.py [internet|local|help]")
    else:
        # Default to internet mode for mobile accessibility
        print("🔄 Starting in Internet Mode for mobile access...")
        print("Use 'python deploy.py --help' for other options")
        start_agent('internet')

if __name__ == '__main__':
    main()