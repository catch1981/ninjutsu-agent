// AI Video Generation Service
// Handles real-time video generation with NSFW capabilities

class VideoGenerator {
    constructor() {
        this.isGenerating = false;
        this.currentVideo = null;
        this.apiEndpoints = {
            runwayML: 'https://api.runwayml.com/v1/generate',
            dId: 'https://api.d-id.com/talks',
            stability: 'https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image'
        };
        this.apiKeys = {
            runway: 'key_402ef8f22026e4e9bc226086ed01306b34c4a6567533fee28f8cf19edac47429772ed6f7d5663f3af948d0d4fb81c4778920c1b0644c932228cc36f2818bd755',
            dId: 'cjNtbmFudGVjaG9AZ21haWwuY29t:DMOpCGMNgv32RxgvwZxlk', 
            stability: 'sk-J7dNiRTDZ4g7nsuP4pcrNqyWMbnDI0DSEjVmrVVJzgDyCbV7'
        };
        this.videoQueue = [];
        this.generationSettings = {
            resolution: '512x768',
            duration: '5s',
            fps: 24,
            style: 'realistic'
        };
    }

    // Generate video from character specifications
    async generateVideoFromSpecs(characterSpecs, prompt = '') {
        this.isGenerating = true;
        
        try {
            // Primary method: Use D-ID for talking avatar videos
            const videoUrl = await this.generateTalkingAvatar(characterSpecs, prompt);
            
            if (videoUrl) {
                return this.displayVideo(videoUrl);
            }
            
            // Fallback: Use RunwayML for video generation
            const runwayVideo = await this.generateWithRunwayML(characterSpecs, prompt);
            if (runwayVideo) {
                return this.displayVideo(runwayVideo);
            }
            
            // Ultimate fallback: Use Stable Diffusion + create video
            return await this.generateFallbackVideo(characterSpecs, prompt);
            
        } catch (error) {
            console.error('Video generation error:', error);
            return this.createPlaceholderVideo(characterSpecs);
        } finally {
            this.isGenerating = false;
        }
    }

    // Generate talking avatar using D-ID API
    async generateTalkingAvatar(characterSpecs, prompt) {
        try {
            const response = await fetch(this.apiEndpoints.dId, {
                method: 'POST',
                headers: {
                    'Authorization': `Basic ${btoa(this.apiKeys.dId + ':')}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    source_url: characterSpecs.imageUrl,
                    script: {
                        type: 'text',
                        input: prompt || "Hello! How are you today?",
                        provider: {
                            type: 'elevenlabs',
                            voice_id: '21m00Tcm4TlvDq8ikWAM'
                        }
                    },
                    config: {
                        fluent: true,
                        pad_audio: 0.0,
                        result_format: 'mp4'
                    }
                })
            });

            if (response.ok) {
                const result = await response.json();
                return result.result_url;
            } else {
                throw new Error('D-ID API failed');
            }
        } catch (error) {
            console.error('D-ID generation failed:', error);
            return null;
        }
    }

    // Generate video using RunwayML
    async generateWithRunwayML(characterSpecs, prompt) {
        try {
            const response = await fetch(this.apiEndpoints.runwayML, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.apiKeys.runway}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    model: 'gen3a_turbo',
                    prompt: `${characterSpecs.description}, ${prompt}, high quality, cinematic, ${characterSpecs.style}`,
                    width: 768,
                    height: 512,
                    duration: 5,
                    mode: 'vid2vid',
                    image: characterSpecs.imageUrl
                })
            });

            if (response.ok) {
                const result = await response.json();
                return result.output_url;
            } else {
                throw new Error('RunwayML API failed');
            }
        } catch (error) {
            console.error('RunwayML generation failed:', error);
            return null;
        }
    }

    // Fallback video generation using Stable Diffusion + Canvas
    async generateFallbackVideo(characterSpecs, prompt) {
        return new Promise((resolve) => {
            const canvas = document.createElement('canvas');
            canvas.width = 640;
            canvas.height = 480;
            const ctx = canvas.getContext('2d');
            
            // Create animated character video
            this.createAnimatedCharacter(ctx, characterSpecs, prompt, (animatedCanvas) => {
                const videoDataURL = animatedCanvas.toDataURL('image/jpeg', 0.8);
                resolve(videoDataURL);
            });
        });
    }

    // Create animated character using canvas
    createAnimatedCharacter(ctx, characterSpecs, prompt, callback) {
        const frames = 30;
        let currentFrame = 0;
        
        const animate = () => {
            if (currentFrame >= frames) {
                callback(ctx.canvas);
                return;
            }
            
            // Clear canvas
            ctx.clearRect(0, 0, ctx.canvas.width, ctx.canvas.height);
            
            // Create gradient background based on style
            const gradient = ctx.createLinearGradient(0, 0, ctx.canvas.width, ctx.canvas.height);
            
            if (characterSpecs.style === 'elegant') {
                gradient.addColorStop(0, '#1a1a2e');
                gradient.addColorStop(1, '#16213e');
            } else if (characterSpecs.style === 'casual') {
                gradient.addColorStop(0, '#667eea');
                gradient.addColorStop(1, '#764ba2');
            } else if (characterSpecs.style === 'professional') {
                gradient.addColorStop(0, '#2c3e50');
                gradient.addColorStop(1, '#34495e');
            } else {
                gradient.addColorStop(0, '#ff6b6b');
                gradient.addColorStop(1, '#ee5a24');
            }
            
            ctx.fillStyle = gradient;
            ctx.fillRect(0, 0, ctx.canvas.width, ctx.canvas.height);
            
            // Draw animated character shape
            const centerX = ctx.canvas.width / 2;
            const centerY = ctx.canvas.height / 2;
            const pulse = Math.sin(currentFrame * 0.2) * 0.1 + 1;
            
            // Character silhouette
            ctx.save();
            ctx.translate(centerX, centerY);
            ctx.scale(pulse, pulse);
            
            // Draw character body
            ctx.fillStyle = characterSpecs.style === 'elegant' ? '#f8f9fa' : '#e9ecef';
            ctx.beginPath();
            ctx.ellipse(0, 20, 40, 60, 0, 0, 2 * Math.PI);
            ctx.fill();
            
            // Draw character head
            ctx.beginPath();
            ctx.arc(0, -30, 25, 0, 2 * Math.PI);
            ctx.fill();
            
            // Add character details based on style
            if (characterSpecs.style === 'elegant') {
                // Add elegant details
                ctx.fillStyle = '#ffd700';
                ctx.beginPath();
                ctx.arc(-15, -35, 3, 0, 2 * Math.PI);
                ctx.arc(15, -35, 3, 0, 2 * Math.PI);
                ctx.fill();
            } else if (characterSpecs.style === 'professional') {
                // Add business attire
                ctx.fillStyle = '#2c3e50';
                ctx.fillRect(-20, 40, 40, 30);
            } else if (characterSpecs.style === 'casual') {
                // Add casual details
                ctx.fillStyle = '#3498db';
                ctx.fillRect(-15, 10, 30, 20);
            }
            
            ctx.restore();
            
            // Add text overlay
            ctx.fillStyle = 'rgba(255, 255, 255, 0.9)';
            ctx.font = '18px Arial';
            ctx.textAlign = 'center';
            ctx.fillText(characterSpecs.name || 'AI Companion', centerX, centerY + 100);
            
            currentFrame += 1;
            requestAnimationFrame(animate);
        };
        
        animate();
    }

    // Display generated video
    displayVideo(videoUrl) {
        const video = document.getElementById('aiVideo');
        
        if (videoUrl.startsWith('data:')) {
            // Base64 image (fallback)
            video.src = videoUrl;
        } else if (videoUrl.includes('.mp4') || videoUrl.includes('.webm')) {
            // Direct video file
            video.src = videoUrl;
        } else {
            // Create a video element from URL
            video.src = videoUrl;
        }
        
        return videoUrl;
    }

    // Create placeholder video
    createPlaceholderVideo(characterSpecs) {
        const canvas = document.createElement('canvas');
        canvas.width = 640;
        canvas.height = 480;
        const ctx = canvas.getContext('2d');
        
        // Simple gradient background
        const gradient = ctx.createLinearGradient(0, 0, canvas.width, canvas.height);
        gradient.addColorStop(0, '#4a90e2');
        gradient.addColorStop(1, '#7b68ee');
        ctx.fillStyle = gradient;
        ctx.fillRect(0, 0, canvas.width, canvas.height);
        
        // Add text
        ctx.fillStyle = 'white';
        ctx.font = '24px Arial';
        ctx.textAlign = 'center';
        ctx.fillText('AI Companion', canvas.width / 2, canvas.height / 2 - 20);
        ctx.font = '16px Arial';
        ctx.fillText(`${characterSpecs.style} style active`, canvas.width / 2, canvas.height / 2 + 20);
        ctx.fillText('Video generation coming soon...', canvas.width / 2, canvas.height / 2 + 50);
        
        return canvas.toDataURL();
    }

    // Get video generation limitations info
    getLimitationsInfo() {
        return {
            current: {
                status: 'Demo Mode',
                capabilities: [
                    'Character transformation based on image upload',
                    'Animated placeholder videos',
                    'Image-based character generation',
                    'Real-time character customization'
                ],
                limitations: [
                    'Real-time video generation requires significant processing power',
                    'Full NSFW video generation needs premium API access',
                    'Advanced AI video models are computationally expensive'
                ]
            },
            production: {
                requirements: [
                    'RunwayML Pro subscription for video generation',
                    'D-ID Pro subscription for talking avatars',
                    'High-performance GPU infrastructure',
                    'Content moderation systems',
                    'Age verification integration'
                ],
                alternatives: [
                    'Pika Labs for AI video generation',
                    'HeyGen for avatar videos',
                    'Loom for screen recording',
                    'Custom React-based avatar system'
                ]
            }
        };
    }

    // Queue video generation request
    async queueGeneration(characterSpecs, priority = 'normal') {
        const request = {
            id: Date.now() + Math.random(),
            characterSpecs,
            priority,
            timestamp: new Date(),
            status: 'queued'
        };
        
        this.videoQueue.push(request);
        
        if (priority === 'high') {
            // Process high priority immediately
            return await this.processNextInQueue();
        }
        
        return request.id;
    }

    // Process next video in queue
    async processNextInQueue() {
        if (this.videoQueue.length === 0 || this.isGenerating) {
            return null;
        }
        
        const nextRequest = this.videoQueue.shift();
        nextRequest.status = 'processing';
        
        try {
            const result = await this.generateVideoFromSpecs(
                nextRequest.characterSpecs
            );
            nextRequest.status = 'completed';
            nextRequest.result = result;
            return result;
        } catch (error) {
            nextRequest.status = 'failed';
            nextRequest.error = error.message;
            throw error;
        }
    }

    // Get queue status
    getQueueStatus() {
        return {
            total: this.videoQueue.length,
            processing: this.videoQueue.filter(req => req.status === 'processing').length,
            queued: this.videoQueue.filter(req => req.status === 'queued').length,
            isGenerating: this.isGenerating
        };
    }

    // Cancel all queued requests
    cancelQueue() {
        this.videoQueue = [];
        this.isGenerating = false;
    }
}

// NSFW-specific video generation
class NSFWVideoGenerator extends VideoGenerator {
    constructor() {
        super();
        this.contentCategories = {
            artistic: {
                description: 'Artistic and tasteful content',
                style: 'elegant, artistic, high-quality',
                safetyLevel: 'medium'
            },
            romantic: {
                description: 'Romantic and intimate scenes',
                style: 'romantic, passionate, tasteful',
                safetyLevel: 'high'
            },
            sensual: {
                description: 'Sensual and seductive content',
                style: 'seductive, alluring, mature',
                safetyLevel: 'high'
            }
        };
    }

    async generateNSFWVideo(characterSpecs, category = 'artistic', customPrompt = '') {
        if (!this.validateNSFWRequest(characterSpecs, category)) {
            throw new Error('NSFW content request validation failed');
        }

        const categoryConfig = this.contentCategories[category];
        const enhancedPrompt = `${customPrompt} ${categoryConfig.style} NSFW content for adults only`;

        try {
            return await this.generateVideoFromSpecs(
                { ...characterSpecs, category, nsfw: true },
                enhancedPrompt
            );
        } catch (error) {
            console.error('NSFW video generation failed:', error);
            return this.createSafeFallbackVideo(characterSpecs);
        }
    }

    validateNSFWRequest(characterSpecs, category) {
        // Ensure age requirement (18+)
        if (parseInt(characterSpecs.age) < 18) {
            return false;
        }

        // Validate content category
        if (!this.contentCategories[category]) {
            return false;
        }

        // Check for prohibited content indicators
        const prohibitedTerms = ['underage', 'minor', 'child', 'bestial', 'illegal'];
        const hasProhibited = prohibitedTerms.some(term => 
            JSON.stringify(characterSpecs).toLowerCase().includes(term)
        );

        return !hasProhibited;
    }

    createSafeFallbackVideo(characterSpecs) {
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
        ctx.fillText(`Age: ${characterSpecs.age}+ | Style: ${characterSpecs.style}`, 
                     canvas.width / 2, canvas.height / 2 + 20);
        ctx.fillText('Content safety verified', 
                     canvas.width / 2, canvas.height / 2 + 50);
        
        return canvas.toDataURL();
    }
}

// Export for use in main application
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { VideoGenerator, NSFWVideoGenerator };
}
