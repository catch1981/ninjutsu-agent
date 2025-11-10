"""
Ninjutsu Agent - Internet Accessible Interface

A cloud-deployed, mobile-friendly cybersecurity testing interface
accessible from anywhere via the internet.
"""

from flask import Flask, render_template_string, request, jsonify
import json
import os
import threading
import time
from datetime import datetime
import uuid

app = Flask(__name__)

# Global agent instance and session management
agent = None
conversation_history = {}
scan_results = {}
user_sessions = {}

class InternetAccessibleAgent:
    """Cloud-ready agent with session management"""
    
    def __init__(self):
        self.is_running = False
        self.sessions = {}
    
    def start(self):
        self.is_running = True
        return True
    
    def create_session(self, session_id):
        """Create a new user session"""
        self.sessions[session_id] = {
            'id': session_id,
            'created': datetime.now().isoformat(),
            'context': {
                'current_target': None,
                'last_scan_type': None,
                'user_preferences': {
                    'verbosity': 'normal',
                    'auto_explain': True,
                    'show_progress': True,
                    'mobile_optimized': True
                }
            },
            'conversation': [],
            'scan_results': {}
        }
        return self.sessions[session_id]
    
    def get_session(self, session_id):
        """Get existing session or create new one"""
        if session_id not in self.sessions:
            return self.create_session(session_id)
        return self.sessions[session_id]
    
    def process_message(self, session_id, message, image_data=None, speech_data=None):
        """Process message for specific session"""
        session = self.get_session(session_id)
        
        # Add user message to session history
        session['conversation'].append({
            'type': 'user',
            'content': message,
            'image': image_data is not None,
            'speech': speech_data is not None,
            'timestamp': datetime.now().isoformat()
        })
        
        # Analyze message intent
        intent = self.analyze_intent(message.lower())
        
        # Generate response
        response = self.generate_response(intent, message, session)
        
        # Add assistant response
        session['conversation'].append({
            'type': 'assistant',
            'content': response['message'],
            'data': response.get('data'),
            'timestamp': datetime.now().isoformat()
        })
        
        return response
    
    def analyze_intent(self, message):
        """Mobile-optimized intent analysis"""
        intent = {
            'action': 'chat',
            'scan_type': None,
            'target': None,
            'confidence': 0.0,
            'is_mobile': True
        }
        
        # Mobile-friendly target extraction
        import re
        ip_pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
        url_pattern = r'https?://[^\s]+'
        
        # Look for targets in message
        for pattern in [ip_pattern, url_pattern]:
            match = re.search(pattern, message)
            if match:
                intent['target'] = match.group()
                break
        
        # Mobile shortcuts
        if 'local' in message or 'this' in message:
            intent['target'] = '127.0.0.1'
        elif 'my ip' in message or 'what\'s my ip' in message:
            intent['target'] = 'check_external_ip'
        
        # Quick actions for mobile
        if any(word in message for word in ['quick', 'fast', 'simple']):
            intent['scan_type'] = 'quick_vulnerability'
            intent['action'] = 'scan'
        elif 'scan' in message and 'vuln' in message:
            intent['scan_type'] = 'vulnerability'
            intent['action'] = 'scan'
        elif 'recon' in message or 'discover' in message:
            intent['scan_type'] = 'reconnaissance'
            intent['action'] = 'scan'
        elif 'help' in message or 'what can you do' in message:
            intent['action'] = 'help'
        elif 'status' in message:
            intent['action'] = 'status'
        elif 'clear' in message:
            intent['action'] = 'clear'
        
        return intent
    
    def generate_response(self, intent, original_message, session):
        """Generate mobile-optimized response"""
        if intent['action'] == 'scan':
            return self.generate_scan_response(intent, session)
        elif intent['action'] == 'help':
            return self.generate_help_response()
        elif intent['action'] == 'status':
            return self.generate_status_response(session)
        elif intent['action'] == 'clear':
            return self.generate_clear_response(session)
        else:
            return self.generate_chat_response(original_message)
    
    def generate_scan_response(self, intent, session):
        """Generate scan response optimized for mobile"""
        target = intent.get('target', '127.0.0.1')
        scan_type = intent.get('scan_type', 'vulnerability')
        
        # Update session context
        session['context']['current_target'] = target
        session['context']['last_scan_type'] = scan_type
        
        message = f"🔍 **Security Scan Starting**\n\n"
        message += f"**Target:** {target}\n"
        message += f"**Scan Type:** {scan_type.replace('_', ' ').title()}\n\n"
        
        if scan_type == 'vulnerability':
            message += "🛡️ **Vulnerability Assessment**\n"
            message += "• Security headers check\n"
            message += "• SSL/TLS analysis\n"
            message += "• Common vulnerabilities\n"
            message += "• Configuration issues\n\n"
        elif scan_type == 'reconnaissance':
            message += "🕵️ **Reconnaissance**\n"
            message += "• Host discovery\n"
            message += "• Port scanning\n"
            message += "• Service detection\n"
            message += "• OS fingerprinting\n\n"
        elif 'quick' in scan_type:
            message += "⚡ **Quick Assessment**\n"
            message += "• Basic security check\n"
            message += "• Essential vulnerabilities\n"
            message += "• Rapid analysis\n\n"
        
        message += "⏱️ **Duration:** 30-60 seconds\n"
        message += "📱 **Mobile-friendly results**\n\n"
        message += "🔄 **Scanning in progress...**"
        
        return {
            'message': message,
            'type': 'scan_start',
            'scan_type': scan_type,
            'target': target,
            'mobile_optimized': True
        }
    
    def generate_help_response(self):
        """Generate mobile-friendly help"""
        message = """🔐 **Ninjutsu Agent - Mobile Security Testing**

📱 **Mobile-Optimized Interface**

**🔍 Quick Scans:**
• "Quick scan my phone"
• "Check localhost" 
• "Find vulnerabilities"
• "Recon my network"

**💬 Natural Language:**
• "Is 192.168.1.1 secure?"
• "Scan 127.0.0.1 for problems"
• "What services are running?"
• "Check if this is safe"

**📊 Available Features:**
• Vulnerability Assessment
• Network Reconnaissance  
• Security Testing
• Real-time Results

**🎯 Mobile Tips:**
• Works on all devices
• Touch-friendly interface
• Voice input supported
• Image upload available

**⚠️ Safety:**
• Only test authorized systems
• Educational purposes
• Responsible disclosure

**Ready to scan? Try: "Quick scan localhost"**"""
        
        return {
            'message': message,
            'type': 'help',
            'mobile_optimized': True
        }
    
    def generate_status_response(self, session):
        """Generate mobile status"""
        message = f"""📊 **Agent Status**

**🤖 Status:** {'🟢 Online' if self.is_running else '🔴 Offline'}
**🎯 Current Target:** {session['context'].get('current_target', 'None')}
**🔍 Last Scan:** {session['context'].get('last_scan_type', 'None')}
**📱 Session:** {session['id'][:8]}...
**⏰ Created:** {session['created'][:19]}

**📈 Activity:**
• Conversations: {len(session['conversation'])}
• Scans: {len(session['scan_results'])}

**🔧 Mobile Features:**
✅ Touch optimized
✅ Voice input
✅ Image analysis
✅ Real-time updates

**Ready for next scan!**"""
        
        return {
            'message': message,
            'type': 'status',
            'mobile_optimized': True
        }
    
    def generate_clear_response(self, session):
        """Generate clear response"""
        session['conversation'] = []
        session['scan_results'] = {}
        session['context'] = {
            'current_target': None,
            'last_scan_type': None,
            'user_preferences': {
                'verbosity': 'normal',
                'auto_explain': True,
                'show_progress': True,
                'mobile_optimized': True
            }
        }
        
        message = """🧹 **Session Cleared**

**Reset:**
✅ Conversation history
✅ Scan results
✅ Session context

**📱 Mobile Interface Ready**
Try: "Quick scan localhost" or "Help"
        
        return {
            'message': message,
            'type': 'clear',
            'mobile_optimized': True
        }
    
    def generate_chat_response(self, message):
        """Generate conversational response"""
        responses = [
            "📱 Mobile security testing ready! Try 'Quick scan localhost'",
            "🔐 Your cybersecurity assistant is online. What would you like to test?",
            "🛡️ Ready to scan! Ask me to check any target for vulnerabilities",
            "💬 Natural language scanning available. Try: 'Is 192.168.1.1 secure?'"
        ]
        
        import random
        response_text = random.choice(responses)
        
        return {
            'message': response_text,
            'type': 'chat',
            'mobile_optimized': True
        }

# Initialize cloud agent
agent = InternetAccessibleAgent()
agent.start()

# Mobile-first HTML Template
MOBILE_HTML = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
    <title>Ninjutsu Agent - Mobile Security Testing</title>
    <meta name="description" content="Mobile cybersecurity testing interface">
    <meta name="theme-color" content="#667eea">
    
    <style>
        * { 
            margin: 0; 
            padding: 0; 
            box-sizing: border-box; 
            -webkit-tap-highlight-color: transparent;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            height: 100vh;
            display: flex;
            flex-direction: column;
            overflow: hidden;
            user-select: none;
        }
        
        .header {
            background: rgba(0,0,0,0.2);
            padding: 1rem;
            border-bottom: 1px solid rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
        }
        
        .header h1 {
            font-size: 1.5rem;
            margin-bottom: 0.5rem;
            text-align: center;
        }
        
        .header .status {
            text-align: center;
            font-size: 0.9rem;
            opacity: 0.8;
        }
        
        .main-container {
            flex: 1;
            display: flex;
            flex-direction: column;
            padding: 0.5rem;
        }
        
        .messages {
            flex: 1;
            overflow-y: auto;
            background: rgba(255,255,255,0.05);
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 0.5rem;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.1);
        }
        
        .message {
            margin-bottom: 1rem;
            padding: 1rem;
            border-radius: 16px;
            max-width: 90%;
            line-height: 1.5;
            word-wrap: break-word;
        }
        
        .user-message {
            background: linear-gradient(45deg, #667eea 0%, #764ba2 100%);
            margin-left: auto;
            text-align: right;
        }
        
        .assistant-message {
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(255,255,255,0.1);
        }
        
        .quick-actions {
            display: flex;
            gap: 0.5rem;
            margin-bottom: 1rem;
            overflow-x: auto;
            padding: 0.5rem 0;
        }
        
        .quick-button {
            padding: 0.8rem 1.2rem;
            background: rgba(255,255,255,0.1);
            border: 1px solid rgba(255,255,255,0.2);
            border-radius: 25px;
            color: white;
            cursor: pointer;
            font-size: 0.9rem;
            white-space: nowrap;
            transition: all 0.3s ease;
            touch-action: manipulation;
        }
        
        .quick-button:active {
            transform: scale(0.95);
        }
        
        .quick-button:hover {
            background: rgba(255,255,255,0.2);
        }
        
        .input-section {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        
        .input-container {
            display: flex;
            gap: 0.5rem;
            align-items: center;
        }
        
        .message-input {
            flex: 1;
            padding: 1rem 1.5rem;
            border: none;
            border-radius: 25px;
            background: rgba(255,255,255,0.1);
            color: white;
            font-size: 1rem;
            outline: none;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255,255,255,0.2);
        }
        
        .message-input::placeholder {
            color: rgba(255,255,255,0.6);
        }
        
        .input-buttons {
            display: flex;
            gap: 0.5rem;
        }
        
        .input-button {
            padding: 1rem;
            border: none;
            border-radius: 25px;
            cursor: pointer;
            font-size: 1.2rem;
            transition: all 0.3s ease;
            min-width: 50px;
            touch-action: manipulation;
        }
        
        .input-button:active {
            transform: scale(0.9);
        }
        
        .voice-button {
            background: linear-gradient(45deg, #4CAF50, #45a049);
            color: white;
        }
        
        .image-button {
            background: linear-gradient(45deg, #2196F3, #1976D2);
            color: white;
        }
        
        .send-button {
            background: linear-gradient(45deg, #ff6b6b, #ee5a52);
            color: white;
            font-weight: bold;
        }
        
        .input-button:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }
        
        .voice-button.listening {
            background: linear-gradient(45deg, #f44336, #d32f2f);
            animation: pulse 1s infinite;
        }
        
        @keyframes pulse {
            0% { transform: scale(1); }
            50% { transform: scale(1.1); }
            100% { transform: scale(1); }
        }
        
        .typing-indicator {
            display: none;
            padding: 1rem;
            background: rgba(255,255,255,0.1);
            border-radius: 16px;
            max-width: 90%;
            margin-bottom: 1rem;
        }
        
        .typing-dots {
            display: flex;
            gap: 0.3rem;
            justify-content: center;
        }
        
        .typing-dot {
            width: 8px;
            height: 8px;
            background: rgba(255,255,255,0.6);
            border-radius: 50%;
            animation: typing 1.4s infinite;
        }
        
        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }
        
        @keyframes typing {
            0%, 60%, 100% { transform: translateY(0); }
            30% { transform: translateY(-10px); }
        }
        
        .status-bar {
            position: fixed;
            bottom: 0.5rem;
            right: 0.5rem;
            background: rgba(0,0,0,0.7);
            padding: 0.5rem 1rem;
            border-radius: 20px;
            font-size: 0.8rem;
            backdrop-filter: blur(10px);
        }
        
        .connection-info {
            background: rgba(255,255,255,0.1);
            padding: 0.5rem;
            border-radius: 8px;
            margin-bottom: 0.5rem;
            font-size: 0.8rem;
            text-align: center;
        }
        
        .upload-area {
            border: 2px dashed rgba(255,255,255,0.3);
            border-radius: 8px;
            padding: 1rem;
            text-align: center;
            margin-top: 0.5rem;
            display: none;
            font-size: 0.9rem;
        }
        
        .upload-area.active {
            display: block;
        }
        
        /* Mobile optimizations */
        @media (max-width: 768px) {
            .header h1 {
                font-size: 1.3rem;
            }
            
            .message {
                padding: 0.8rem;
                font-size: 0.95rem;
            }
            
            .quick-button {
                padding: 0.6rem 1rem;
                font-size: 0.85rem;
            }
            
            .message-input {
                padding: 0.8rem 1.2rem;
                font-size: 0.95rem;
            }
        }
        
        @media (max-width: 480px) {
            .header {
                padding: 0.8rem;
            }
            
            .main-container {
                padding: 0.3rem;
            }
            
            .messages {
                padding: 0.8rem;
            }
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🔐 Ninjutsu Agent</h1>
        <p class="status" id="connectionStatus">🟢 Connected - Mobile Ready</p>
    </div>
    
    <div class="main-container">
        <div class="connection-info">
            <strong>🌐 Internet Accessible</strong> | Session: <span id="sessionId">...</span>
        </div>
        
        <div class="quick-actions">
            <button class="quick-button" onclick="sendQuickMessage('Quick scan localhost')">⚡ Quick Scan</button>
            <button class="quick-button" onclick="sendQuickMessage('Check vulnerabilities on 127.0.0.1')">🛡️ Vulnerabilities</button>
            <button class="quick-button" onclick="sendQuickMessage('Reconnaissance on localhost')">🕵️ Recon</button>
            <button class="quick-button" onclick="sendQuickMessage('Help')">💡 Help</button>
            <button class="quick-button" onclick="sendQuickMessage('Status')">📊 Status</button>
        </div>
        
        <div class="messages" id="messages">
            <div class="assistant-message">
                <strong>🔐 Ninjutsu Agent - Mobile Security Testing</strong><br><br>
                📱 <strong>Mobile-Optimized Interface</strong><br><br>
                💬 <strong>Natural Language:</strong> "Is localhost secure?"<br>
                ⚡ <strong>Quick Scans:</strong> Fast vulnerability checks<br>
                🎤 <strong>Voice Input:</strong> Speak your commands<br>
                📷 <strong>Image Support:</strong> Upload diagrams/screenshots<br><br>
                <em>Try: "Quick scan my phone" or "Check localhost"</em>
            </div>
        </div>
        
        <div class="typing-indicator" id="typing">
            <div class="typing-dots">
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
            </div>
        </div>
        
        <div class="input-section">
            <div class="upload-area" id="uploadArea">
                <p>📷 Tap to upload image or take photo</p>
                <input type="file" id="imageInput" accept="image/*" capture="camera" style="display: none" onchange="handleImageSelect(event)">
            </div>
            
            <div class="input-container">
                <input type="text" class="message-input" id="messageInput" 
                       placeholder="Type: 'Quick scan localhost' or speak..." 
                       autocomplete="off"
                       onkeypress="handleKeyPress(event)">
                <div class="input-buttons">
                    <button class="input-button voice-button" id="voiceButton" onclick="toggleVoice()" title="Voice Input">🎤</button>
                    <button class="input-button image-button" id="imageButton" onclick="toggleImageUpload()" title="Image Upload">📷</button>
                    <button class="input-button send-button" id="sendButton" onclick="sendMessage()" title="Send">📤</button>
                </div>
            </div>
        </div>
    </div>
    
    <div class="status-bar">
        <span id="agentStatus">● Online</span>
    </div>

    <script>
        // Session management
        let sessionId = localStorage.getItem('ninjutsu_session') || generateSessionId();
        localStorage.setItem('ninjutsu_session', sessionId);
        
        let isListening = false;
        let isImageMode = false;
        let recognition = null;
        let uploadedImage = null;
        
        // Update session display
        document.getElementById('sessionId').textContent = sessionId.substring(0, 8) + '...';
        
        function generateSessionId() {
            return 'sess_' + Math.random().toString(36).substring(2) + Date.now().toString(36);
        }
        
        // Initialize speech recognition
        if ('webkitSpeechRecognition' in window) {
            recognition = new webkitSpeechRecognition();
            recognition.continuous = false;
            recognition.interimResults = false;
            recognition.lang = 'en-US';
            
            recognition.onstart = function() {
                isListening = true;
                document.getElementById('voiceButton').classList.add('listening');
                document.getElementById('messageInput').placeholder = 'Listening... Speak now';
            };
            
            recognition.onresult = function(event) {
                const transcript = event.results[0][0].transcript;
                document.getElementById('messageInput').value = transcript;
                sendMessage();
            };
            
            recognition.onend = function() {
                isListening = false;
                document.getElementById('voiceButton').classList.remove('listening');
                document.getElementById('messageInput').placeholder = 'Type: Quick scan localhost or speak...';
            };
            
            recognition.onerror = function(event) {
                console.error('Speech recognition error:', event.error);
                isListening = false;
                document.getElementById('voiceButton').classList.remove('listening');
            };
        }
        
        function toggleVoice() {
            if (!recognition) {
                addMessage('🎤 Voice recognition not supported on this device', 'assistant');
                return;
            }
            
            if (isListening) {
                recognition.stop();
            } else {
                recognition.start();
            }
        }
        
        function toggleImageUpload() {
            isImageMode = !isImageMode;
            const uploadArea = document.getElementById('uploadArea');
            const imageButton = document.getElementById('imageButton');
            
            if (isImageMode) {
                uploadArea.classList.add('active');
                imageButton.style.transform = 'scale(0.9)';
                // Auto-open file picker on mobile
                setTimeout(() => {
                    document.getElementById('imageInput').click();
                }, 100);
            } else {
                uploadArea.classList.remove('active');
                imageButton.style.transform = 'scale(1)';
            }
        }
        
        function handleImageSelect(event) {
            const file = event.target.files[0];
            if (file) {
                processImage(file);
            }
        }
        
        function processImage(file) {
            const reader = new FileReader();
            reader.onload = function(e) {
                uploadedImage = {
                    src: e.target.result,
                    name: file.name,
                    description: 'Mobile image upload'
                };
                
                addMessage('📷 Image uploaded successfully', 'user');
                
                // Auto-send for analysis
                setTimeout(() => {
                    const message = "Analyze this image for security information";
                    sendMessage(message);
                }, 500);
            };
            reader.readAsDataURL(file);
            
            // Reset image mode
            isImageMode = false;
            document.getElementById('uploadArea').classList.remove('active');
            document.getElementById('imageButton').style.transform = 'scale(1)';
        }
        
        function sendQuickMessage(message) {
            document.getElementById('messageInput').value = message;
            sendMessage();
        }
        
        function handleKeyPress(event) {
            if (event.key === 'Enter' && !event.shiftKey) {
                event.preventDefault();
                sendMessage();
            }
        }
        
        function sendMessage(customMessage = null) {
            const message = customMessage || document.getElementById('messageInput').value.trim();
            if (!message && !uploadedImage) return;
            
            // Add user message
            addMessage(message, 'user');
            document.getElementById('messageInput').value = '';
            document.getElementById('sendButton').disabled = true;
            
            // Show typing indicator
            showTyping();
            
            // Prepare request data
            const requestData = {
                session_id: sessionId,
                message: message,
                image: uploadedImage ? {
                    src: uploadedImage.src,
                    name: uploadedImage.name,
                    description: uploadedImage.description
                } : null,
                speech: isListening,
                mobile: true
            };
            
            // Send to server
            fetch('/mobile_chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(requestData)
            })
            .then(response => response.json())
            .then(data => {
                hideTyping();
                addMessage(data.message, 'assistant', data);
                
                // Handle speech output
                if (data.enable_speech && 'speechSynthesis' in window) {
                    const utterance = new SpeechSynthesisUtterance(data.speech_text);
                    speechSynthesis.speak(utterance);
                }
                
                // Clear uploaded image
                if (uploadedImage) {
                    uploadedImage = null;
                }
            })
            .catch(error => {
                hideTyping();
                addMessage('❌ Connection error. Please check your internet and try again.', 'assistant');
            })
            .finally(() => {
                document.getElementById('sendButton').disabled = false;
                document.getElementById('messageInput').focus();
            });
        }
        
        function addMessage(content, type, data = null) {
            const messageDiv = document.createElement('div');
            messageDiv.className = `message ${type}-message`;
            
            // Add timestamp for mobile
            const timestamp = new Date().toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'});
            content += `<br><small style="opacity: 0.6; font-size: 0.8rem;">${timestamp}</small>`;
            
            messageDiv.innerHTML = content.replace(/\\n/g, '<br>');
            document.getElementById('messages').appendChild(messageDiv);
            document.getElementById('messages').scrollTop = document.getElementById('messages').scrollHeight;
            
            // Haptic feedback for mobile
            if (navigator.vibrate) {
                navigator.vibrate(50);
            }
        }
        
        function showTyping() {
            document.getElementById('typing').style.display = 'block';
        }
        
        function hideTyping() {
            document.getElementById('typing').style.display = 'none';
        }
        
        // Initialize
        document.getElementById('messageInput').focus();
        
        // Auto-scroll to bottom on new messages
        const messagesDiv = document.getElementById('messages');
        const observer = new MutationObserver(() => {
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        });
        observer.observe(messagesDiv, { childList: true });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """Main mobile interface"""
    return render_template_string(MOBILE_HTML)

@app.route('/mobile_chat', methods=['POST'])
def mobile_chat():
    """Handle mobile chat messages"""
    data = request.get_json()
    session_id = data.get('session_id')
    message = data.get('message', '')
    image_data = data.get('image')
    speech_data = data.get('speech', False)
    
    if not session_id:
        return jsonify({'error': 'Session ID required'}), 400
    
    if not message and not image_data:
        return jsonify({'error': 'Message or image is required'}), 400
    
    # Process message with session
    response = agent.process_message(session_id, message, image_data, speech_data)
    
    return jsonify(response)

@app.route('/status')
def get_status():
    """Get mobile status"""
    return jsonify({
        'is_running': agent.is_running,
        'total_sessions': len(agent.sessions),
        'internet_accessible': True,
        'mobile_optimized': True,
        'features': ['text', 'voice', 'image']
    })

# Cloud deployment helper functions
def create_tunnel_instructions():
    """Create instructions for internet access"""
    return """
    
🌐 INTERNET ACCESS SETUP
========================

To make your Ninjutsu Agent accessible from the internet:

1. **Local Network Access:**
   - Find your computer's IP address
   - Access via: http://YOUR-IP:5000

2. **Cloud Tunnel (Recommended):**
   
   Option A - ngrok (Free):
   ```bash
   # Install ngrok
   npm install -g ngrok
   
   # Start tunnel
   ngrok http 5000
   ```
   - Copy the HTTPS URL from ngrok output
   - Share that URL to access from anywhere

   Option B - Cloudflare Tunnel (Free):
   ```bash
   # Install cloudflared
   # Download from cloudflare.com
   
   # Create tunnel
   cloudflared tunnel --url http://localhost:5000
   ```
   - Use the provided URL for internet access

3. **Phone Access:**
   - Open the internet URL on your phone
   - Works on iOS and Android
   - Mobile-optimized interface

4. **Security Notes:**
   - Only share trusted URLs
   - Use HTTPS when available
   - Consider password protection
   - Monitor access logs

🔐 For Educational Use Only
"""

if __name__ == '__main__':
    print("=" * 80)
    print("🔐 NINJUTSU AGENT - INTERNET ACCESSIBLE MOBILE INTERFACE")
    print("=" * 80)
    print("🌐 Starting web server on port 5000...")
    print("📱 Mobile-optimized interface")
    print("🌍 Internet accessible (configure tunnel)")
    print("🔗 Local access: http://localhost:5000")
    print()
    print(create_tunnel_instructions())
    print("=" * 80)
    
    # Create necessary directories
    os.makedirs('uploads', exist_ok=True)
    os.makedirs('output', exist_ok=True)
    
    # Start with internet access enabled
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)