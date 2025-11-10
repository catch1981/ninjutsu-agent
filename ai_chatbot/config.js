// Configuration file for AI Video Chatbot
// Contains API endpoints, settings, and application configuration

const CONFIG = {
    // API Endpoints
    APIs: {
        // NSFW Content Generation APIs
        huggingface: {
            endpoint: 'https://api.huggingface.co/models/runwayml/stable-diffusion-v1-5',
            key: 'YOUR_HUGGINGFACE_API_KEY',
            description: 'Hugging Face API for NSFW image generation'
        },
        
        deepai: {
            endpoint: 'https://api.deepai.org/api/nsfw-detector',
            key: 'YOUR_DEEPAI_API_KEY',
            description: 'DeepAI API for content detection and moderation'
        },
        
        openai: {
            endpoint: 'https://api.openai.com/v1/chat/completions',
            key: 'YOUR_OPENAI_API_KEY',
            model: 'gpt-3.5-turbo',
            description: 'OpenAI API for adult chat and conversation'
        },
        
        // Video Generation APIs
        runwayml: {
            endpoint: 'https://api.runwayml.com/v1/generate',
            key: 'YOUR_RUNWAY_API_KEY',
            model: 'gen3a_turbo',
            description: 'RunwayML API for AI video generation'
        },
        
        dId: {
            endpoint: 'https://api.d-id.com/talks',
            key: 'YOUR_D_ID_API_KEY',
            description: 'D-ID API for talking avatar video generation'
        },
        
        stability: {
            endpoint: 'https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image',
            key: 'YOUR_STABILITY_API_KEY',
            description: 'Stability AI API for high-quality image generation'
        }
    },
    
    // Application Settings
    settings: {
        // Content Safety
        ageVerification: true,
        minimumAge: 18,
        contentModeration: true,
        
        // Video Generation
        videoQuality: 'high',
        videoDuration: 5, // seconds
        frameRate: 24,
        resolution: {
            width: 768,
            height: 512
        },
        
        // Character Customization
        maxTransformations: 50,
        characterMemory: true,
        personalityDepth: 'medium',
        
        // Voice Settings
        voiceEnabled: true,
        voiceRate: 0.9,
        voicePitch: 1.1,
        voiceVolume: 0.8,
        
        // Chat Settings
        maxMessageLength: 2000,
        responseDelay: [1000, 3000], // min-max milliseconds
        conversationMemory: 100, // number of messages to remember
    },
    
    // Content Categories and Filters
    content: {
        allowedNSFWCategories: [
            'artistic',
            'romantic', 
            'sensual'
        ],
        
        blockedTerms: [
            'underage', 'minor', 'child', 'teenager', 'schoolgirl', 'schoolboy',
            'animal', 'beast', 'zoo', 'bestial',
            'kill', 'murder', 'death', 'torture', 'violence', 'blood'
        ],
        
        adultKeywords: [
            'sexy', 'hot', 'intimate', 'romantic', 'passionate', 'seductive',
            'attractive', 'beautiful', 'gorgeous', 'alluring', 'desirable'
        ]
    },
    
    // UI Configuration
    ui: {
        theme: 'dark',
        animations: true,
        soundEffects: true,
        notificationDuration: 2000,
        maxImageSize: 10 * 1024 * 1024, // 10MB
        supportedImageTypes: ['image/jpeg', 'image/png', 'image/webp']
    },
    
    // Security Settings
    security: {
        sessionTimeout: 3600000, // 1 hour
        rateLimit: {
            messages: 60, // per minute
            imageUploads: 10, // per hour
            videoGenerations: 5 // per hour
        },
        encryption: {
            enabled: true,
            algorithm: 'AES-256'
        }
    },
    
    // Development/Production Mode
    environment: {
        mode: 'demo', // 'demo' | 'development' | 'production'
        debug: true,
        logging: {
            level: 'info',
            console: true,
            file: false
        }
    },
    
    // Features Toggle
    features: {
        videoGeneration: true,
        nsfwContent: true,
        voiceChat: true,
        imageAnalysis: true,
        characterTransformation: true,
        realTimeChat: true,
        contentModeration: true
    }
};

// API Key Configuration Instructions
const API_SETUP_INSTRUCTIONS = {
    huggingface: {
        steps: [
            '1. Visit https://huggingface.co/',
            '2. Create a free account',
            '3. Go to Settings > Access Tokens',
            '4. Create a new token with "Read" permissions',
            '5. Copy the token to CONFIG.APIs.huggingface.key'
        ],
        pricing: 'Free tier available, Pro from $9/month'
    },
    
    deepai: {
        steps: [
            '1. Visit https://deepai.org/',
            '2. Sign up for free account',
            '3. Go to Dashboard > API Keys',
            '4. Generate new API key',
            '5. Copy the key to CONFIG.APIs.deepai.key'
        ],
        pricing: 'Free tier: 100 calls/day, Pro from $5/month'
    },
    
    openai: {
        steps: [
            '1. Visit https://platform.openai.com/',
            '2. Create account and add billing',
            '3. Go to API Keys section',
            '4. Create new secret key',
            '5. Copy to CONFIG.APIs.openai.key'
        ],
        pricing: 'Pay-per-use, roughly $0.002 per 1K tokens'
    },
    
    runwayml: {
        steps: [
            '1. Visit https://runwayml.com/',
            '2. Sign up for account',
            '3. Go to Pricing and select plan',
            '4. Get API key from dashboard',
            '5. Copy to CONFIG.APIs.runwayml.key'
        ],
        pricing: 'Starter $15/month, Pro $75/month'
    },
    
    dId: {
        steps: [
            '1. Visit https://www.d-id.com/',
            '2. Create account',
            '3. Choose subscription plan',
            '4. Get API key from dashboard',
            '5. Copy to CONFIG.APIs.dId.key'
        ],
        pricing: 'Creator $5.90/month, Pro $29.90/month'
    }
};

// Utility functions
const CONFIG_UTILS = {
    // Validate API configuration
    validateAPIConfig: function() {
        const missingKeys = [];
        
        Object.keys(CONFIG.APIs).forEach(api => {
            if (CONFIG.APIs[api].key === 'YOUR_API_KEY_HERE' || !CONFIG.APIs[api].key) {
                missingKeys.push(api);
            }
        });
        
        if (missingKeys.length > 0) {
            console.warn('Missing API keys for:', missingKeys.join(', '));
            console.log('See API_SETUP_INSTRUCTIONS for setup guide');
        }
        
        return missingKeys.length === 0;
    },
    
    // Get API status
    getAPIStatus: function() {
        const status = {};
        
        Object.keys(CONFIG.APIs).forEach(api => {
            status[api] = {
                configured: CONFIG.APIs[api].key !== 'YOUR_API_KEY_HERE' && CONFIG.APIs[api].key,
                endpoint: CONFIG.APIs[api].endpoint
            };
        });
        
        return status;
    },
    
    // Toggle features
    toggleFeature: function(featureName) {
        if (CONFIG.features.hasOwnProperty(featureName)) {
            CONFIG.features[featureName] = !CONFIG.features[featureName];
            console.log(`Feature '${featureName}' ${CONFIG.features[featureName] ? 'enabled' : 'disabled'}`);
        } else {
            console.error(`Unknown feature: ${featureName}`);
        }
    }
};

// Export configuration
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { CONFIG, API_SETUP_INSTRUCTIONS, CONFIG_UTILS };
} else {
    window.CONFIG = CONFIG;
    window.API_SETUP_INSTRUCTIONS = API_SETUP_INSTRUCTIONS;
    window.CONFIG_UTILS = CONFIG_UTILS;
}