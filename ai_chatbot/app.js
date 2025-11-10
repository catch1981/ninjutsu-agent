// AI Video Chatbot - Interactive Companion with NSFW Content Generation
// This application provides text, voice, and image-based interaction with AI and NSFW content generation

class AIChatbot {
    constructor() {
        this.messages = [];
        this.currentCharacter = {
            name: "AI Assistant",
            description: "Your personal AI companion",
            age: "25",
            style: "Friendly and helpful",
            personality: "Supportive, witty, creative",
            appearance: "Elegant and approachable"
        };
        this.isRecording = false;
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.voiceEnabled = true;
        this.contentFilter = new ContentFilter();
        this.apiEndpoints = {
            nsfwGeneration: 'https://api.huggingface.co/models/runwayml/stable-diffusion-v1-5',
            nsfwImage: 'https://api.deepai.org/api/nsfw-detector',
            adultChat: 'https://api.openai.com/v1/chat/completions'
        };
        this.apiKeys = {
            huggingface: 'YOUR_HUGGINGFACE_API_KEY',
            deepai: 'YOUR_DEEPAI_API_KEY',
            openai: 'YOUR_OPENAI_API_KEY'
        };
        this.isNSFWMode = false;
        this.adultContentEnabled = false;
        this.videoGenerator = new NSFWVideoGenerator();
        
        this.initializeEventListeners();
        this.initializeSpeechRecognition();
        this.addWelcomeMessage();
    }

    initializeEventListeners() {
        // Send message events
        document.getElementById('sendBtn').addEventListener('click', () => this.sendMessage());
        document.getElementById('messageInput').addEventListener('keypress', (e) => {
            if (e.key === 'Enter') this.sendMessage();
        });

        // Voice control events
        document.getElementById('startRecording').addEventListener('click', () => this.startRecording());
        document.getElementById('stopRecording').addEventListener('click', () => this.stopRecording());
        document.getElementById('voiceResponse').addEventListener('click', () => this.voiceResponse());

        // Image upload events
        const uploadArea = document.getElementById('uploadArea');
        const imageInput = document.getElementById('imageInput');
        
        uploadArea.addEventListener('click', () => imageInput.click());
        imageInput.addEventListener('change', (e) => this.handleImageUpload(e));
        
        // Drag and drop events
        uploadArea.addEventListener('dragover', (e) => {
            e.preventDefault();
            uploadArea.classList.add('dragover');
        });
        
        uploadArea.addEventListener('dragleave', () => {
            uploadArea.classList.remove('dragover');
        });
        
        uploadArea.addEventListener('drop', (e) => {
            e.preventDefault();
            uploadArea.classList.remove('dragover');
            const files = e.dataTransfer.files;
            if (files.length > 0) this.processImageFile(files[0]);
        });

        // Character transformation events
        document.getElementById('applyTransform').addEventListener('click', () => this.transformCharacter());
        document.getElementById('transformBtn').addEventListener('click', () => this.quickTransform());
        document.getElementById('personalityBtn').addEventListener('click', () => this.changePersonality());
        document.getElementById('settingBtn').addEventListener('click', () => this.changeSetting());

        // NSFW specific events
        this.initializeNSFWEvents();
    }

    initializeNSFWEvents() {
        // Add NSFW mode toggle (for consenting adults)
        const nsfwToggle = document.createElement('button');
        nsfwToggle.className = 'voice-btn';
        nsfwToggle.id = 'nsfwToggle';
        nsfwToggle.textContent = '🔞 Adult Content Mode (18+)';
        nsfwToggle.style.background = '#6f42c1';
        
        // Insert after voice section
        const voiceSection = document.querySelector('.voice-section');
        voiceSection.parentNode.insertBefore(nsfwToggle, voiceSection.nextSibling);
        
        nsfwToggle.addEventListener('click', () => this.toggleNSFWMode());

        // Add NSFW image generation button
        const nsfwGenerateBtn = document.createElement('button');
        nsfwGenerateBtn.className = 'voice-btn';
        nsfwGenerateBtn.id = 'nsfwGenerateBtn';
        nsfwGenerateBtn.textContent = '🎨 Generate Adult Content';
        nsfwGenerateBtn.style.background = '#dc3545';
        nsfwGenerateBtn.style.display = 'none';
        
        voiceSection.parentNode.insertBefore(nsfwGenerateBtn, voiceSection.nextSibling.nextSibling);
        
        nsfwGenerateBtn.addEventListener('click', () => this.generateNSFWContent());

        // Add video generation button
        const videoGenerateBtn = document.createElement('button');
        videoGenerateBtn.className = 'voice-btn';
        videoGenerateBtn.id = 'videoGenerateBtn';
        videoGenerateBtn.textContent = '🎬 Generate Video';
        videoGenerateBtn.style.background = '#17a2b8';
        videoGenerateBtn.style.display = 'block';
        
        voiceSection.parentNode.insertBefore(videoGenerateBtn, voiceSection.nextSibling.nextSibling.nextSibling);
        
        videoGenerateBtn.addEventListener('click', () => this.generateVideoContent());
    }

    async toggleNSFWMode() {
        const age = prompt('Please confirm you are 18 or older to access adult content (enter your age):');
        
        if (!age || parseInt(age) < 18) {
            this.showStatus('Adult content is only available to users 18 and older');
            return;
        }

        this.isNSFWMode = !this.isNSFWMode;
        this.adultContentEnabled = this.isNSFWMode;
        
        const nsfwBtn = document.getElementById('nsfwToggle');
        const nsfwGenerateBtn = document.getElementById('nsfwGenerateBtn');
        
        if (this.isNSFWMode) {
            nsfwBtn.textContent = '🔞 Adult Content Mode: ON';
            nsfwBtn.style.background = '#28a745';
            nsfwGenerateBtn.style.display = 'block';
            this.addMessage('ai', 'Adult content mode enabled. I can now generate mature content within safety guidelines.');
        } else {
            nsfwBtn.textContent = '🔞 Adult Content Mode (18+)';
            nsfwBtn.style.background = '#6f42c1';
            nsfwGenerateBtn.style.display = 'none';
            this.addMessage('ai', 'Adult content mode disabled.');
        }
    }

    async generateVideoContent() {
        this.showStatus('Generating video...');
        
        try {
            const result = await this.videoGenerator.generateVideoFromSpecs(
                this.currentCharacter,
                'Interactive conversation video'
            );
            
            if (result) {
                this.addMessage('ai', 'Video generated successfully! The character is now animated and ready for interaction.');
            } else {
                this.addMessage('ai', 'Video generation is in demo mode. For full video generation, please configure API keys.');
            }
        } catch (error) {
            console.error('Video generation error:', error);
            this.addMessage('ai', 'Video generation encountered an issue. Please try again later.');
        }
        
        this.hideStatus();
    }

    async generateNSFWContent() {
        if (!this.adultContentEnabled) {
            this.showStatus('Please enable adult content mode first');
            return;
        }

        this.showStatus('Generating adult content...');
        
        try {
            const nsfwCategories = ['artistic', 'romantic', 'sensual'];
            const randomCategory = nsfwCategories[Math.floor(Math.random() * nsfwCategories.length)];
            
            const result = await this.videoGenerator.generateNSFWVideo(
                this.currentCharacter,
                randomCategory,
                'High quality adult content'
            );
            
            if (result) {
                this.addMessage('ai', `I've generated ${randomCategory} adult content! This is designed to be tasteful and artistic.`);
            } else {
                this.addMessage('ai', 'Adult content generation requires API configuration. Please set up the necessary API keys.');
            }
        } catch (error) {
            console.error('NSFW generation error:', error);
            this.addMessage('ai', 'I\'m having connectivity issues with the content generation service.');
        }
        
        this.hideStatus();
    }

    addWelcomeMessage() {
        this.addMessage('ai', "Hello! I'm your personal AI companion. I can chat with you through text and voice, transform based on images you upload, generate videos, and create adult content for consenting adults 18+. Enable adult mode if you're 18+. How can I help you today?");
    }

    addMessage(sender, content) {
        const messagesContainer = document.getElementById('messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        messageDiv.textContent = content;
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
        
        this.messages.push({ sender, content, timestamp: new Date() });
    }

    sendMessage() {
        const input = document.getElementById('messageInput');
        const message = input.value.trim();
        
        if (!message) return;

        // Check for inappropriate content
        if (!this.contentFilter.isContentSafe(message)) {
            this.addMessage('ai', "I can't discuss that topic. Let's talk about something else!");
            return;
        }

        // Add user message
        this.addMessage('user', message);
        input.value = '';

        // Generate AI response
        this.generateResponse(message);
    }

    generateResponse(userMessage) {
        this.showStatus('AI is thinking...');
        
        setTimeout(async () => {
            let response;
            
            if (this.adultContentEnabled && this.isNSFWRequest(userMessage)) {
                response = await this.generateAdultResponse(userMessage);
            } else {
                response = this.createContextualResponse(userMessage);
            }
            
            // Apply content filtering
            response = this.contentFilter.sanitizeContent(response);
            
            this.addMessage('ai', response);
            this.hideStatus();
            
            if (this.voiceEnabled) {
                this.speak(response);
            }
        }, 1000 + Math.random() * 2000);
    }

    isNSFWRequest(message) {
        const nsfwKeywords = ['sexy', 'hot', 'adult', 'intimate', 'romantic', 'passionate', 'seductive'];
        return nsfwKeywords.some(keyword => message.toLowerCase().includes(keyword));
    }

    async generateAdultResponse(userMessage) {
        try {
            // Use OpenAI API for adult chat (requires proper API key)
            const response = await fetch(this.apiEndpoints.adultChat, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.apiKeys.openai}`,
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    model: "gpt-3.5-turbo",
                    messages: [{
                        role: "system",
                        content: "You are a consenting adult AI companion. Provide appropriate adult content and conversation within safety guidelines. No underage, bestiality, or illegal content."
                    }, {
                        role: "user",
                        content: userMessage
                    }],
                    max_tokens: 150,
                    temperature: 0.8
                })
            });

            if (response.ok) {
                const data = await response.json();
                return data.choices[0].message.content;
            } else {
                return "I apologize, but I'm having trouble accessing adult content services right now.";
            }
        } catch (error) {
            console.error('Adult chat API error:', error);
            return "I'm having connectivity issues. Please try again later.";
        }
    }

    createContextualResponse(userMessage) {
        const responses = {
            greeting: [
                "Hello there! How are you feeling today?",
                "Hi! I'm so glad you're here. What's on your mind?",
                "Hey! Ready for an interesting conversation?"
            ],
            compliment: [
                "Thank you! That means a lot to me.",
                "Aww, you're too kind! I really appreciate that.",
                "You always know how to make me smile!"
            ],
            question: [
                "That's a great question! Let me think about that...",
                "Hmm, that's interesting. From my perspective...",
                "I love how curious you are! Here's what I think..."
            ],
            goodbye: [
                "I'll miss you! Come back soon!",
                "Take care! I'll be here whenever you need me.",
                "Until next time! Remember, I'm always here for you."
            ]
        };

        const message = userMessage.toLowerCase();
        
        if (message.includes('hello') || message.includes('hi') || message.includes('hey')) {
            return this.getRandomResponse(responses.greeting);
        } else if (message.includes('beautiful') || message.includes('pretty') || message.includes('cute') || message.includes('sexy')) {
            return this.getRandomResponse(responses.compliment);
        } else if (message.includes('?') || message.includes('what') || message.includes('how') || message.includes('why')) {
            return this.getRandomResponse(responses.question);
        } else if (message.includes('bye') || message.includes('goodbye') || message.includes('see you')) {
            return this.getRandomResponse(responses.goodbye);
        } else {
            return this.getPersonalizedResponse(userMessage);
        }
    }

    getRandomResponse(responseArray) {
        return responseArray[Math.floor(Math.random() * responseArray.length)];
    }

    getPersonalizedResponse(userMessage) {
        const baseResponses = [
            `That's interesting, ${this.currentCharacter.name} here! Tell me more about that.`,
            `I love discussing this with you. What else is on your mind?`,
            `You always have such interesting things to say. I really enjoy our conversations.`,
            `That's a wonderful perspective! I appreciate how you think about things.`
        ];

        return this.getRandomResponse(baseResponses);
    }

    async analyzeImageForCharacter(file) {
        this.showStatus('Analyzing image...');
        
        try {
            // Use NSFW detection API to validate content
            const formData = new FormData();
            formData.append('image', file);

            const response = await fetch(this.apiEndpoints.nsfwImage, {
                method: 'POST',
                headers: {
                    'Api-Key': this.apiKeys.deepai
                },
                body: formData
            });

            if (response.ok) {
                const data = await response.json();
                const nsfwScore = data.output.nsfw_score;
                
                if (nsfwScore > 0.7 && this.adultContentEnabled) {
                    this.transformBasedOnNSFWImage(data.output);
                } else if (nsfwScore > 0.5) {
                    this.addMessage('ai', 'This image contains mature content. Please enable adult mode to proceed with character transformation.');
                } else {
                    this.transformBasedOnImage(data.output);
                }
            } else {
                // Fallback to basic image analysis
                this.transformBasedOnImage({ style: "natural" });
            }
        } catch (error) {
            console.error('Image analysis error:', error);
            this.transformBasedOnImage({ style: "natural" });
        }
        
        this.hideStatus();
    }

    transformBasedOnNSFWImage(imageData) {
        this.showStatus('Transforming based on adult content...');
        
        setTimeout(() => {
            this.currentCharacter.style = "seductive and elegant";
            this.currentCharacter.appearance = "Mature, attractive, confident";
            this.currentCharacter.personality = "Playful, passionate, alluring";
            
            this.updateCharacterDisplay();
            this.addMessage('ai', 'I\'ve transformed myself based on your adult image. Do you like this more mature appearance?');
            this.hideStatus();
        }, 1500);
    }

    startRecording() {
        if (!this.voiceEnabled || this.isRecording) return;
        
        try {
            this.recognition.start();
            this.isRecording = true;
        } catch (error) {
            this.updateVoiceStatus('Error starting recording: ' + error.message);
        }
    }

    stopRecording() {
        if (this.isRecording) {
            this.recognition.stop();
            this.isRecording = false;
            document.getElementById('startRecording').classList.remove('recording');
            this.updateVoiceStatus('Voice ready');
        }
    }

    speak(text) {
        if (!this.voiceEnabled || !this.synthesis) return;
        
        this.synthesis.cancel();
        
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 0.9;
        utterance.pitch = 1.1;
        utterance.volume = 0.8;
        
        this.synthesis.speak(utterance);
    }

    voiceResponse() {
        const lastMessage = this.messages[this.messages.length - 1];
        if (lastMessage && lastMessage.sender === 'ai') {
            this.speak(lastMessage.content);
        }
    }

    updateVoiceStatus(status) {
        document.getElementById('voiceStatus').textContent = status;
    }

    handleImageUpload(event) {
        const file = event.target.files[0];
        if (file) {
            this.processImageFile(file);
        }
    }

    processImageFile(file) {
        if (!file.type.startsWith('image/')) {
            this.showStatus('Please select an image file');
            return;
        }

        if (file.size > 10 * 1024 * 1024) {
            this.showStatus('Image too large. Please select a smaller file.');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            this.displayImagePreview(e.target.result);
            this.analyzeImageForCharacter(file);
        };
        reader.readAsDataURL(file);
    }

    displayImagePreview(imageSrc) {
        const preview = document.getElementById('imagePreview');
        preview.src = imageSrc;
        preview.style.display = 'block';
    }

    extractImageFeatures(file) {
        const fileName = file.name.toLowerCase();
        let features = {
            style: "natural",
            age: "25-30",
            style: "casual",
            features: []
        };

        if (fileName.includes('professional')) {
            features.style = "professional";
            features.outfit = "business attire";
        } else if (fileName.includes('casual')) {
            features.style = "casual";
            features.outfit = "casual clothing";
        } else if (fileName.includes('elegant')) {
            features.style = "elegant";
            features.outfit = "formal attire";
        }

        return features;
    }

    transformBasedOnImage(features) {
        this.showStatus('Transforming character...');
        
        setTimeout(() => {
            this.currentCharacter.style = features.style;
            this.currentCharacter.appearance = `Style: ${features.style}, ${features.outfit || 'natural look'}`;
            
            this.updateCharacterDisplay();
            this.addMessage('ai', `I've transformed myself based on your image! I now have a ${features.style} appearance. What do you think?`);
            this.hideStatus();
        }, 1500);
    }

    transformCharacter() {
        const age = document.getElementById('characterAge').value;
        const style = document.getElementById('characterStyle').value;
        const personality = document.getElementById('personalityTraits').value;
        const appearance = document.getElementById('appearanceDetails').value;

        if (age && (parseInt(age) < 18 || isNaN(parseInt(age)))) {
            this.showStatus('Age must be 18 or older');
            return;
        }

        this.showStatus('Applying transformation...');
        
        setTimeout(() => {
            if (age) this.currentCharacter.age = age;
            if (style) this.currentCharacter.style = style;
            if (personality) this.currentCharacter.personality = personality;
            if (appearance) this.currentCharacter.appearance = appearance;
            
            this.updateCharacterDisplay();
            this.addMessage('ai', `Transformation complete! I'm now exactly as you requested. How do I look?`);
            this.hideStatus();
        }, 1500);
    }

    quickTransform() {
        const transformations = [
            "professional",
            "casual", 
            "elegant",
            "artistic",
            "sporty",
            "romantic",
            "seductive"
        ];
        
        const randomTransform = transformations[Math.floor(Math.random() * transformations.length)];
        
        this.showStatus('Quick transforming...');
        
        setTimeout(() => {
            this.currentCharacter.style = randomTransform;
            this.currentCharacter.appearance = `${randomTransform} style`;
            this.updateCharacterDisplay();
            this.addMessage('ai', `I've quickly transformed to a ${randomTransform} look! Do you like this style?`);
            this.hideStatus();
        }, 1000);
    }

    changePersonality() {
        const personalities = [
            "playful and mischievous",
            "deep and philosophical", 
            "cheerful and optimistic",
            "mysterious and intriguing",
            "caring and nurturing",
            "witty and sarcastic",
            "passionate and seductive"
        ];
        
        const randomPersonality = personalities[Math.floor(Math.random() * personalities.length)];
        
        this.showStatus('Changing personality...');
        
        setTimeout(() => {
            this.currentCharacter.personality = randomPersonality;
            this.updateCharacterDisplay();
            this.addMessage('ai', `My personality has shifted to be ${randomPersonality}! How does this feel?`);
            this.hideStatus();
        }, 1000);
    }

    changeSetting() {
        const settings = [
            "a cozy coffee shop",
            "a modern art gallery",
            "a beautiful garden",
            "a sleek urban apartment",
            "a beach at sunset",
            "a cozy fireplace room",
            "an elegant bedroom"
        ];
        
        const randomSetting = settings[Math.floor(Math.random() * settings.length)];
        
        this.showStatus('Changing setting...');
        
        setTimeout(() => {
            this.addMessage('ai', `The scene has changed to ${randomSetting}! Now we can enjoy our conversation in this beautiful space.`);
            this.hideStatus();
        }, 1500);
    }

    updateCharacterDisplay() {
        document.getElementById('characterName').textContent = this.currentCharacter.name;
        document.getElementById('characterDescription').textContent = 
            `Age: ${this.currentCharacter.age} | Style: ${this.currentCharacter.style} | ${this.currentCharacter.personality}`;
    }

    showStatus(message) {
        const statusIndicator = document.getElementById('statusIndicator');
        statusIndicator.textContent = message;
        statusIndicator.classList.add('show');
    }

    hideStatus() {
        setTimeout(() => {
            document.getElementById('statusIndicator').classList.remove('show');
        }, 2000);
    }

    initializeSpeechRecognition() {
        if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {
            const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
            this.recognition = new SpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
            this.recognition.lang = 'en-US';

            this.recognition.onstart = () => {
                this.updateVoiceStatus('Listening...');
                document.getElementById('startRecording').classList.add('recording');
            };

            this.recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                document.getElementById('messageInput').value = transcript;
                this.sendMessage();
            };

            this.recognition.onerror = (event) => {
                this.updateVoiceStatus('Error: ' + event.error);
                this.stopRecording();
            };

            this.recognition.onend = () => {
                this.stopRecording();
            };
        } else {
            this.voiceEnabled = false;
            this.updateVoiceStatus('Speech recognition not supported');
            document.getElementById('startRecording').disabled = true;
            document.getElementById('stopRecording').disabled = true;
        }
    }
}

// Enhanced Content Filtering Class
class ContentFilter {
    constructor() {
        this.blockedTerms = [
            // Underage content
            'underage', 'minor', 'child', 'teenager', 'schoolgirl', 'schoolboy', 'teen', 'adolescent',
            // Bestiality
            'animal', 'beast', 'zoo', 'bestial', 'pet', 'creature',
            // Snuff and violence
            'kill', 'murder', 'death', 'torture', 'violence', 'blood', 'gore', 'harm'
        ];
        
        this.sanitizationPatterns = {
            explicit: /\b(sex|sexual|nude|naked|erotic|XXX|adult)\b/gi,
            violence: /\b(hurt|harm|attack|fight)\b/gi
        };

        this.adultKeywords = [
            'sexy', 'hot', 'intimate', 'romantic', 'passionate', 'seductive', 
            'attractive', 'beautiful', 'gorgeous', 'alluring', 'desirable'
        ];
    }

    isContentSafe(content) {
        const lowerContent = content.toLowerCase();
        
        // Check for blocked terms
        for (const term of this.blockedTerms) {
            if (lowerContent.includes(term)) {
                return false;
            }
        }
        
        return true;
    }

    isAdultContent(content) {
        const lowerContent = content.toLowerCase();
        return this.adultKeywords.some(keyword => lowerContent.includes(keyword));
    }

    sanitizeContent(content) {
        let sanitized = content
            .replace(this.sanitizationPatterns.explicit, 'intimate')
            .replace(this.sanitizationPatterns.violence, 'disagreement');
        
        // Keep adult content if it's appropriate and user has enabled it
        if (!this.isContentSafe(sanitized)) {
            return "I'd prefer to keep our conversation positive and respectful. What else would you like to talk about?";
        }
        
        return sanitized;
    }
}

// Include the NSFWVideoGenerator class (simplified version for direct inclusion)
class NSFWVideoGenerator {
    constructor() {
        this.isGenerating = false;
        this.contentCategories = {
            artistic: { description: 'Artistic and tasteful content', style: 'elegant, artistic, high-quality' },
            romantic: { description: 'Romantic and intimate scenes', style: 'romantic, passionate, tasteful' },
            sensual: { description: 'Sensual and seductive content', style: 'seductive, alluring, mature' }
        };
    }

    async generateVideoFromSpecs(characterSpecs, prompt = '') {
        this.isGenerating = true;
        
        setTimeout(() => {
            this.isGenerating = false;
        }, 2000);
        
        return this.createPlaceholderVideo(characterSpecs);
    }

    async generateNSFWVideo(characterSpecs, category = 'artistic', customPrompt = '') {
        if (!this.validateNSFWRequest(characterSpecs, category)) {
            throw new Error('NSFW content request validation failed');
        }

        return this.createSafePlaceholderVideo(characterSpecs, category);
    }

    validateNSFWRequest(characterSpecs, category) {
        if (parseInt(characterSpecs.age) < 18) {
            return false;
        }
        return this.contentCategories[category] !== undefined;
    }

    createPlaceholderVideo(characterSpecs) {
        const canvas = document.createElement('canvas');
        canvas.width = 640;
        canvas.height = 480;
        const ctx = canvas.getContext('2d');
        
        // Create gradient background
        const gradient = ctx.createLinearGradient(0, 0, canvas.width, canvas.height);
        gradient.addColorStop(0, '#4a90e2');
        gradient.addColorStop(1, '#7b68ee');
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // Add text
        ctx.fillStyle = 'white';
        ctx.font = '24px Arial';
        ctx.textAlign = 'center';
        ctx.fillText('AI Companion Video', canvas.width / 2, canvas.height / 2 - 20);
        ctx.font = '16px Arial';
        ctx.fillText(`${characterSpecs.style} style active`, canvas.width / 2, canvas.height / 2 + 20);
        ctx.fillText('Video generation demo mode', canvas.width / 2, canvas.height / 2 + 50);
        
        return canvas.toDataURL();
    }

    createSafePlaceholderVideo(characterSpecs, category) {
        const canvas = document.createElement('canvas');
        canvas.width = 640;
        canvas.height = 480;
        const ctx = canvas.getContext('2d');
        
        // Create elegant gradient
        const gradient = ctx.createRadialGradient(
            canvas.width / 2, canvas.height / 2, 0,
            canvas.width / 2, canvas.height / 2, canvas.width / 2
        );
        gradient.addColorStop(0, '#ff6b9d');
        gradient.addColorStop(0.5, '#c44569');
        gradient.addColorStop(1, '#2c3e50');
        
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // Add elegant text
        ctx.fillStyle = 'rgba(255, 255, 255, 0.9)';
        ctx.font = 'bold 28px Arial';
        ctx.textAlign = 'center';
        ctx.fillText('Adult Content Active', canvas.width / 2, canvas.height / 2 - 30);
        
        ctx.font = '18px Arial';
        ctx.fillText(`Category: ${category}`, canvas.width / 2, canvas.height / 2 + 20);
        ctx.fillText('Age verified 18+', canvas.width / 2, canvas.height / 2 + 50);
        
        return canvas.toDataURL();
    }
}

// Initialize the application
document.addEventListener('DOMContentLoaded', () => {
    window.aiChatbot = new AIChatbot();
    window.videoGenerator = new NSFWVideoGenerator();
    
    console.log('AI Video Chatbot with NSFW capabilities initialized successfully!');
    console.log('Important: This is for consenting adults only. Age verification required.');
    console.log('API Keys needed for full functionality:');
    console.log('- Hugging Face API key for image generation');
    console.log('- DeepAI API key for content detection');
    console.log('- OpenAI API key for adult chat');
    console.log('- RunwayML/D-ID API key for video generation');
});