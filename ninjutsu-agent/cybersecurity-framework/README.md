# Cybersecurity Framework

An interactive cybersecurity framework that interprets natural language requests and executes commands on Ninja OS.

## Features

- Natural language processing for user requests (including red team operations)
- Unrestricted command execution on Ninja OS (no blacklist for red team exercises)
- ChatGPT-like UI with formatted outputs
- Real-time feedback
- Integration with Ninja OS tools (cybersecurity and pentesting tools)
- Support for common red team tasks like exploitation, password cracking, etc.

## Setup

1. Install dependencies:
   ```
   pip install -r backend/requirements.txt
   ```

2. Configure Ninja OS connection in `backend/app.py` (SSH details).

3. Run the backend:
   ```
   python backend/app.py
   ```

4. Open `frontend/index.html` in a browser.

## Usage

The framework runs as a floating background panel in the top-right corner of your screen, offering proactive suggestions and exploit searches while you browse the internet.

- **Background Mode**: The UI stays open as a compact floating window that doesn't interfere with your browsing.
- **Preemptive Suggestions**: Updates every 30 seconds with recommended tasks; click to execute.
- **Exploit Search**: Use the "Search Exploits" button to find vulnerabilities related to websites or software.
- **Code Generation**: Use the "Generate Code" button to auto-generate scripts for backdoors, botnets, or exploits.
- **Code Execution**: After generation, click "Execute Code" to run the script on Ninja OS (requires user confirmation for safety).
- **Script Deployment**: Use the "Deploy Script" button to send generated scripts over the internet to remote hosts via Ninja OS.
- **Minimize/Maximize**: Toggle the panel size to keep it out of the way.
- **Red Team Operations**: Full unrestricted access for penetration testing.

Enter requests like "scan network" or search for exploits while using the internet. The system provides real-time results and explanations.