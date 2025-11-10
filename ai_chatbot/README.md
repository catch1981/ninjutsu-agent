# AI Video Chatbot - Interactive NSFW Companion

A sophisticated AI chatbot that provides real-time video generation, NSFW content creation, and interactive conversation through text, voice, and image upload. Designed for consenting adults with comprehensive safety features.

## 🚀 Features

### Core Functionality
- **Real-time Chat**: Interactive text-based conversation with AI
- **Voice Recognition**: Speech-to-text input for natural interaction
- **Voice Synthesis**: Text-to-speech AI responses
- **Image Upload**: Character transformation based on uploaded images
- **Video Generation**: AI-powered video content creation
- **NSFW Content**: Adult content generation (18+ only with age verification)

### Character Customization
- **Dynamic Transformation**: Change appearance, style, and personality
- **Image-Based Creation**: Transform into uploaded image characteristics
- **Multiple Styles**: Professional, casual, elegant, artistic, romantic, seductive
- **Personality Shifts**: Playful, philosophical, optimistic, mysterious, nurturing
- **Setting Changes**: Coffee shops, galleries, gardens, apartments, beaches

### Safety & Moderation
- **Age Verification**: Mandatory 18+ verification for adult content
- **Content Filtering**: Automatic detection and blocking of inappropriate content
- **Safety Categories**: Only artistic, romantic, and sensual content allowed
- **Term Filtering**: Blocks underage, bestiality, and violent content
- **API Integration**: Uses DeepAI for content moderation

## 🛠️ Installation & Setup

### Prerequisites
- Modern web browser with JavaScript enabled
- Internet connection for API services
- Microphone access for voice features

### Quick Start (Demo Mode)
1. Download all files to a local directory
2. Open `index.html` in a web browser
3. The application runs in demo mode without API keys

### Full Setup (Production Mode)

#### 1. API Keys Required
You'll need API keys from the following services:

**Essential APIs:**
- **DeepAI** - Content moderation ($5/month after free trial)
- **OpenAI** - Adult chat functionality (pay-per-use ~$0.002/1K tokens)

**Optional APIs for Enhanced Features:**
- **Hugging Face** - Image generation (free tier available)
- **RunwayML** - Video generation ($15+/month)
- **D-ID** - Talking avatar videos ($5.90+/month)
- **Stability AI** - High-quality images (pay-per-use)

#### 2. API Setup Instructions

**DeepAI (Required for content safety):**
```
1. Visit: https://deepai.org/
2. Create free account
3. Go to Dashboard > API Keys
4. Generate new key
5. Copy to config.js: CONFIG.APIs.deepai.key
```

**OpenAI (Required for adult chat):**
```
1. Visit: https://platform.openai.com/
2. Create account and add billing
3. Go to API Keys section
4. Create secret key
5. Copy to config.js: CONFIG.APIs.openai.key
```

**Hugging Face (For image generation):**
```
1. Visit: https://huggingface.co/
2. Create account
3. Go to Settings > Access Tokens
4. Create token with "Read" permissions
5. Copy to config.js: CONFIG.APIs.huggingface.key
```

#### 3. Configuration
1. Open `config.js` in a text editor
2. Replace `YOUR_API_KEY_HERE` with your actual API keys
3. Adjust settings as needed
4. Save the file

#### 4. Launch
1. Open `index.html` in a modern web browser
2. Allow microphone permissions if prompted
3. Start chatting!

## 📖 Usage Guide

### Basic Chat
1. Type messages in the input field
2. Press Enter or click Send
3. AI responds with text and voice
4. Conversation history maintained

### Voice Interaction
1. Click "🎤 Start Voice Input"
2. Speak your message
3. AI transcribes and responds
4. Click "🔊 AI Voice Response" to hear AI speak

### Image Upload & Character Creation
1. Click the upload area or drag & drop images
2. AI analyzes the image
3. Character transforms based on image characteristics
4. Customize further with input fields

### NSFW Content Generation (18+)
1. Click "🔞 Adult Content Mode (18+)"
2. Enter your age for verification
3. Enable adult mode
4. Use "🎨 Generate Adult Content" button
5. AI creates tasteful adult content

### Character Transformation
1. Use quick transform buttons (🔄🎭🏞️)
2. Or fill customization form:
   - Age (must be 18+)
   - Style description
   - Personality traits
   - Appearance details
3. Click "Apply Transform"

## 🔧 API Integration Details

### Content Moderation Pipeline
```
User Input → DeepAI NSFW Detection → Content Filtering → AI Response
                                           ↓
Image Upload → Content Analysis → Character Transformation
```

### Video Generation Flow
```
Character Specs → API Selection → Processing → Display
    ↓
D-ID (Avatar) → RunwayML (Video) → Fallback (Canvas)
```

### Adult Content Safety
```
Age Verification → Content Category Selection → Safe Generation → Moderation
```

## ⚙️ Configuration Options

### Settings (config.js)
```javascript
// Content Safety
ageVerification: true,
minimumAge: 18,
contentModeration: true,

// Video Quality
videoQuality: 'high',
videoDuration: 5,
resolution: { width: 768, height: 512 },

// Features Toggle
features: {
    videoGeneration: true,
    nsfwContent: true,
    voiceChat: true,
    // ... more options
}
```

### Security Settings
- Session timeout: 1 hour
- Rate limiting: 60 messages/minute
- Image upload limit: 10/hour
- Video generation limit: 5/hour

## 🚨 Safety Guidelines

### Age Verification
- Mandatory 18+ verification for adult content
- No access to NSFW features for underage users
- Clear age prompts and verification

### Content Restrictions
**Blocked Content:**
- Underage individuals
- Bestiality
- Violence/gore
- Illegal activities

**Allowed Categories (18+ only):**
- Artistic nudity
- Romantic scenes
- Sensual content

### Moderation Features
- Real-time content filtering
- API-based image analysis
- Automatic safety redirects
- User reporting system

## 🔍 Troubleshooting

### Common Issues

**Voice not working:**
- Check browser permissions for microphone
- Ensure HTTPS connection (required for speech recognition)
- Try different browsers (Chrome, Edge work best)

**Images not uploading:**
- Check file size (max 10MB)
- Ensure supported format (JPEG, PNG, WebP)
- Try smaller file

**API errors:**
- Verify API keys in config.js
- Check API service status
- Monitor usage limits

**Video generation failing:**
- APIs may be processing-heavy
- Check internet connection
- Verify API quotas and billing

### Performance Tips
- Use modern browsers for best performance
- Ensure stable internet connection
- Close other tabs to free memory
- Clear browser cache if experiencing issues

## 📊 Technical Specifications

### Browser Support
- **Chrome 88+** (Recommended)
- **Firefox 85+**
- **Safari 14+**
- **Edge 88+**

### Required Features
- JavaScript ES6+
- Web Speech API
- Canvas API
- File API
- Fetch API

### Performance
- **Demo Mode**: Instant loading
- **With APIs**: 2-10 second generation time
- **Memory Usage**: ~50-200MB
- **Network**: 1-5MB per generation

## 🎯 Roadmap

### Planned Features
- [ ] 3D avatar integration
- [ ] Multi-language support
- [ ] Mobile app version
- [ ] Advanced video effects
- [ ] Custom voice models
- [ ] Real-time emotion detection
- [ ] VR/AR compatibility

### API Integrations
- [ ] Replicate for better image quality
- [ ] Midjourney API for art generation
- [ ] ElevenLabs for voice cloning
- [ ] Ready Player Me for 3D avatars

## 📝 License & Legal

### Terms of Use
- **Personal Use Only**: This software is for individual, personal use
- **Age Restriction**: Must be 18+ to access adult features
- **Content Responsibility**: Users responsible for generated content
- **API Terms**: Must comply with all third-party API terms of service

### Disclaimer
This application includes AI-generated content. Users are responsible for ensuring their use complies with local laws and regulations. The developers are not responsible for misuse of the software.

### Privacy
- No data is stored on external servers (except API calls)
- Conversation history stays in browser localStorage
- API calls follow respective service privacy policies
- Users can clear all data via browser settings

## 🤝 Support

### Getting Help
1. Check this documentation first
2. Review browser console for error messages
3. Verify API configurations
4. Check service status pages

### Reporting Issues
When reporting issues, please include:
- Browser type and version
- Error messages (console output)
- Steps to reproduce
- API configuration status

---

**Important Reminder**: This software is designed for consenting adults only. Please use responsibly and in accordance with applicable laws and regulations in your jurisdiction.