# iOS Voice Cloning Deployment Guide

## Integrating IndexTTS with LLM Chat Apps (ChatGPT-style)

This guide covers deploying IndexTTS as a voice cloning system for iOS apps that integrate with LLMs like ChatGPT.

---

## Architecture Overview

### 🎯 Recommended: **Backend API + iOS Client**

```
┌─────────────────┐
│   iOS App       │
│  (Swift/ObjC)   │
└────────┬────────┘
         │ HTTP/WebSocket
         │
┌────────▼─────────────────┐
│  Backend API Server      │
│  (Python FastAPI/Flask)  │
│  ┌──────────────────┐   │
│  │ LLM Integration  │   │
│  │ (OpenAI API)     │   │
│  └────────┬─────────┘   │
│           │                │
│  ┌────────▼─────────┐     │
│  │ IndexTTS Service │     │
│  │ (Optimized)      │     │
│  └──────────────────┘     │
└───────────────────────────┘
```

**Why Backend API?**

- ✅ Model size (~5-10GB) too large for iOS app bundle
- ✅ Requires GPU for reasonable speed
- ✅ Real-time optimization easier on server
- ✅ Voice data privacy (can be encrypted)
- ✅ Can scale horizontally

**Alternative: On-Device (Core ML)**

- ❌ Very difficult - requires model conversion
- ❌ Slower on iOS devices
- ❌ Limited by device memory
- ⚠️ Only consider if privacy is critical requirement

---

## Implementation Strategy

### Phase 1: Backend API Server (Python)

#### 1.1 Create FastAPI Server

```python
# api_server.py
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware
import torch
import torchaudio
import io
import base64
import asyncio
from typing import Optional
from indextts.infer_v2 import IndexTTS2

app = FastAPI()

# CORS for iOS app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize TTS model (load once at startup)
tts_model = None

@app.on_event("startup")
async def load_model():
    global tts_model
    print("Loading IndexTTS model...")
    tts_model = IndexTTS2(
        cfg_path="checkpoints/config.yaml",
        model_dir="checkpoints",
        use_fp16=True,  # Enable FP16 for speed
        use_accel=True,  # Enable acceleration
        use_cuda_kernel=True,  # If CUDA available
    )
    print("Model loaded!")

@app.post("/api/voice/register")
async def register_voice(
    audio: UploadFile = File(...),
    user_id: str = None
):
    """
    Register a user's voice for cloning.
    iOS app uploads 3-5 second audio sample.
    """
    # Read audio file
    audio_bytes = await audio.read()
    audio_file = io.BytesIO(audio_bytes)

    # Save to temporary location
    temp_path = f"voices/{user_id}_voice.wav"
    with open(temp_path, "wb") as f:
        f.write(audio_bytes)

    # Extract voice features (precompute for faster inference)
    # This can be cached and reused
    voice_features = extract_voice_features(temp_path)

    return {
        "user_id": user_id,
        "voice_registered": True,
        "features_cached": True
    }

@app.post("/api/tts/generate")
async def generate_speech(
    text: str,
    user_id: str,
    stream: bool = False
):
    """
    Generate speech from text using cloned voice.
    For LLM integration, this receives LLM response text.
    """
    # Get user's voice file
    voice_path = f"voices/{user_id}_voice.wav"

    if not os.path.exists(voice_path):
        raise HTTPException(status_code=404, detail="Voice not registered")

    # Optimized inference for real-time
    output_path = f"outputs/{user_id}_{int(time.time())}.wav"

    # Use infer_fast with optimized settings
    tts_model.infer_generator(
        spk_audio_prompt=voice_path,
        text=text,
        output_path=output_path,
        max_text_tokens_per_segment=80,  # Shorter segments for lower latency
        num_beams=1,  # Greedy decoding for speed
        max_mel_tokens=400,  # Reduce for faster generation
        stream_return=stream,  # Enable streaming
        **{
            "temperature": 0.8,
            "top_p": 0.8,
            "top_k": 30,
        }
    )

    # Read generated audio
    with open(output_path, "rb") as f:
        audio_data = f.read()

    return {
        "audio_base64": base64.b64encode(audio_data).decode(),
        "sample_rate": 22050,
        "duration": get_audio_duration(output_path)
    }

@app.post("/api/chat/voice")
async def chat_with_voice(
    user_message: str,
    user_id: str,
    llm_provider: str = "openai",
    model: str = "gpt-4"
):
    """
    Complete chat flow: LLM → TTS → Audio response
    """
    # Step 1: Get LLM response
    llm_response = await get_llm_response(
        user_message=user_message,
        provider=llm_provider,
        model=model,
        user_id=user_id  # For context/conversation history
    )

    # Step 2: Generate speech from LLM response
    voice_path = f"voices/{user_id}_voice.wav"
    output_path = f"outputs/{user_id}_{int(time.time())}.wav"

    tts_model.infer_generator(
        spk_audio_prompt=voice_path,
        text=llm_response,
        output_path=output_path,
        max_text_tokens_per_segment=80,
        num_beams=1,
        max_mel_tokens=400,
    )

    # Read audio
    with open(output_path, "rb") as f:
        audio_data = f.read()

    return {
        "text": llm_response,
        "audio_base64": base64.b64encode(audio_data).decode(),
        "sample_rate": 22050
    }

@app.post("/api/chat/voice/stream")
async def chat_with_voice_stream(
    user_message: str,
    user_id: str,
    llm_provider: str = "openai"
):
    """
    Streaming version: Stream LLM response → Stream TTS chunks
    For real-time conversational experience
    """
    async def generate_stream():
        voice_path = f"voices/{user_id}_voice.wav"

        # Stream LLM response
        async for chunk in stream_llm_response(user_message, llm_provider, user_id):
            # As soon as we have a sentence, generate TTS
            if chunk.endswith(('.', '!', '?', '\n')):
                # Generate speech for this sentence
                temp_output = f"outputs/temp_{int(time.time())}.wav"
                tts_model.infer_generator(
                    spk_audio_prompt=voice_path,
                    text=chunk,
                    output_path=temp_output,
                    num_beams=1,
                    max_mel_tokens=200,  # Shorter for streaming
                )

                # Stream audio chunk
                with open(temp_output, "rb") as f:
                    audio_chunk = f.read()
                    yield {
                        "type": "audio",
                        "data": base64.b64encode(audio_chunk).decode(),
                        "text": chunk
                    }

        yield {"type": "done"}

    return StreamingResponse(generate_stream(), media_type="application/json")

async def get_llm_response(user_message: str, provider: str, model: str, user_id: str):
    """Get response from LLM (OpenAI, Anthropic, etc.)"""
    if provider == "openai":
        import openai
        openai.api_key = os.getenv("OPENAI_API_KEY")

        response = openai.ChatCompletion.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_message}
            ],
            # Add conversation history from user_id
        )
        return response.choices[0].message.content

    # Add other providers (Anthropic, etc.)

async def stream_llm_response(user_message: str, provider: str, user_id: str):
    """Stream LLM response sentence by sentence"""
    if provider == "openai":
        import openai
        openai.api_key = os.getenv("OPENAI_API_KEY")

        stream = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": user_message}
            ],
            stream=True
        )

        buffer = ""
        for chunk in stream:
            if chunk.choices[0].delta.content:
                buffer += chunk.choices[0].delta.content
                # Yield complete sentences
                if any(punct in buffer for punct in ['.', '!', '?', '\n']):
                    sentences = split_sentences(buffer)
                    for sentence in sentences[:-1]:  # Yield all but last
                        yield sentence
                    buffer = sentences[-1] if sentences else buffer

        if buffer:
            yield buffer

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

#### 1.2 Optimize for Real-Time Performance

```python
# optimizations.py - Add to your API server

def optimize_tts_model(tts_model):
    """Apply all speed optimizations"""
    # These are applied at initialization, but document them:

    # 1. Use infer_fast() method (already in code)
    # 2. num_beams=1 (greedy decoding)
    # 3. FP16 precision
    # 4. Flash Attention (use_accel=True)
    # 5. Shorter segments for lower latency

    return tts_model

# Configuration for real-time chat
REALTIME_CONFIG = {
    "max_text_tokens_per_segment": 60,  # Shorter for lower latency
    "num_beams": 1,  # Greedy decoding
    "max_mel_tokens": 300,  # Shorter audio chunks
    "temperature": 0.8,
    "top_p": 0.8,
    "segments_bucket_max_size": 2,  # Smaller batches for lower latency
}
```

---

### Phase 2: iOS Client Implementation

#### 2.1 Voice Registration (Swift)

```swift
// VoiceRegistrationService.swift
import Foundation
import AVFoundation

class VoiceRegistrationService {
    let apiBaseURL = "http://your-server.com/api"

    func registerVoice(userId: String, audioURL: URL) async throws -> Bool {
        var request = URLRequest(url: URL(string: "\(apiBaseURL)/voice/register")!)
        request.httpMethod = "POST"

        // Create multipart form data
        let boundary = UUID().uuidString
        request.setValue("multipart/form-data; boundary=\(boundary)", forHTTPHeaderField: "Content-Type")

        var body = Data()

        // Add user_id
        body.append("--\(boundary)\r\n".data(using: .utf8)!)
        body.append("Content-Disposition: form-data; name=\"user_id\"\r\n\r\n".data(using: .utf8)!)
        body.append(userId.data(using: .utf8)!)
        body.append("\r\n".data(using: .utf8)!)

        // Add audio file
        body.append("--\(boundary)\r\n".data(using: .utf8)!)
        body.append("Content-Disposition: form-data; name=\"audio\"; filename=\"voice.wav\"\r\n".data(using: .utf8)!)
        body.append("Content-Type: audio/wav\r\n\r\n".data(using: .utf8)!)
        body.append(try Data(contentsOf: audioURL))
        body.append("\r\n".data(using: .utf8)!)

        body.append("--\(boundary)--\r\n".data(using: .utf8)!)

        request.httpBody = body

        let (data, _) = try await URLSession.shared.data(for: request)
        let response = try JSONDecoder().decode(VoiceRegistrationResponse.self, from: data)

        return response.voice_registered
    }
}

struct VoiceRegistrationResponse: Codable {
    let user_id: String
    let voice_registered: Bool
    let features_cached: Bool
}

// Usage in iOS app
class VoiceCloningViewController: UIViewController {
    let recorder = AVAudioRecorder()
    let registrationService = VoiceRegistrationService()

    @IBAction func recordVoiceSample() {
        // Record 3-5 seconds of audio
        let settings: [String: Any] = [
            AVFormatIDKey: Int(kAudioFormatLinearPCM),
            AVSampleRateKey: 22050,
            AVNumberOfChannelsKey: 1,
            AVLinearPCMBitDepthKey: 16
        ]

        // Record audio...
        // Then register:
        Task {
            do {
                let success = try await registrationService.registerVoice(
                    userId: currentUserId,
                    audioURL: recordedAudioURL
                )
                if success {
                    // Voice registered successfully
                }
            } catch {
                // Handle error
            }
        }
    }
}
```

#### 2.2 Chat with Voice (Swift)

```swift
// VoiceChatService.swift
import Foundation
import AVFoundation

class VoiceChatService {
    let apiBaseURL = "http://your-server.com/api"
    let audioPlayer = AVAudioPlayer()

    func chatWithVoice(userMessage: String, userId: String) async throws -> (text: String, audioURL: URL) {
        var request = URLRequest(url: URL(string: "\(apiBaseURL)/chat/voice")!)
        request.httpMethod = "POST"
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")

        let body: [String: Any] = [
            "user_message": userMessage,
            "user_id": userId,
            "llm_provider": "openai",
            "model": "gpt-4"
        ]

        request.httpBody = try JSONSerialization.data(withJSONObject: body)

        let (data, _) = try await URLSession.shared.data(for: request)
        let response = try JSONDecoder().decode(ChatVoiceResponse.self, from: data)

        // Decode audio
        guard let audioData = Data(base64Encoded: response.audio_base64) else {
            throw NSError(domain: "VoiceChatError", code: 1)
        }

        // Save to temporary file
        let tempURL = FileManager.default.temporaryDirectory
            .appendingPathComponent(UUID().uuidString)
            .appendingPathExtension("wav")

        try audioData.write(to: tempURL)

        return (response.text, tempURL)
    }

    func playAudio(url: URL) {
        do {
            audioPlayer = try AVAudioPlayer(contentsOf: url)
            audioPlayer.play()
        } catch {
            print("Error playing audio: \(error)")
        }
    }
}

struct ChatVoiceResponse: Codable {
    let text: String
    let audio_base64: String
    let sample_rate: Int
}

// Usage in ChatViewController
class ChatViewController: UIViewController {
    let chatService = VoiceChatService()

    func sendMessage(_ text: String) {
        Task {
            do {
                let (llmText, audioURL) = try await chatService.chatWithVoice(
                    userMessage: text,
                    userId: currentUserId
                )

                // Update UI with LLM response
                DispatchQueue.main.async {
                    self.addMessage(text: llmText, isUser: false)
                }

                // Play audio response
                chatService.playAudio(url: audioURL)

            } catch {
                // Handle error
            }
        }
    }
}
```

#### 2.3 Streaming Chat (Advanced)

```swift
// StreamingVoiceChatService.swift
class StreamingVoiceChatService {
    func chatWithVoiceStream(userMessage: String, userId: String) async throws -> AsyncThrowingStream<ChatChunk, Error> {
        return AsyncThrowingStream { continuation in
            Task {
                var request = URLRequest(url: URL(string: "\(apiBaseURL)/chat/voice/stream")!)
                request.httpMethod = "POST"
                request.setValue("application/json", forHTTPHeaderField: "Content-Type")

                let body: [String: Any] = [
                    "user_message": userMessage,
                    "user_id": userId,
                    "llm_provider": "openai"
                ]

                request.httpBody = try JSONSerialization.data(withJSONObject: body)

                let (bytes, _) = try await URLSession.shared.bytes(for: request)

                for try await line in bytes.lines {
                    if let data = line.data(using: .utf8),
                       let chunk = try? JSONDecoder().decode(ChatChunk.self, from: data) {
                        continuation.yield(chunk)

                        if chunk.type == "done" {
                            continuation.finish()
                            return
                        }
                    }
                }
            }
        }
    }
}

struct ChatChunk: Codable {
    let type: String
    let data: String?  // Base64 audio
    let text: String?
}

// Usage
Task {
    for try await chunk in try await streamingService.chatWithVoiceStream(userMessage: text, userId: userId) {
        if chunk.type == "audio", let audioData = chunk.data {
            // Play audio chunk immediately
            playAudioChunk(base64Data: audioData)
        }

        if let text = chunk.text {
            // Update UI with streaming text
            updateChatBubble(text: text)
        }
    }
}
```

---

### Phase 3: Optimization & Deployment

#### 3.1 Performance Targets

| Metric                     | Target      | Notes                |
| -------------------------- | ----------- | -------------------- |
| **Voice Registration**     | < 5 seconds | One-time setup       |
| **TTS Generation**         | < 2 seconds | For typical response |
| **End-to-End (LLM + TTS)** | < 5 seconds | Total latency        |
| **Streaming Latency**      | < 1 second  | First audio chunk    |
| **Audio Quality**          | 22050 Hz    | Sufficient for voice |

#### 3.2 Optimization Checklist

**Backend:**

- ✅ Use `infer_fast()` method
- ✅ Set `num_beams=1` (greedy decoding)
- ✅ Enable FP16 precision
- ✅ Enable Flash Attention (`use_accel=True`)
- ✅ Cache voice features (don't recompute)
- ✅ Use shorter segments (`max_text_tokens_per_segment=60-80`)
- ✅ Reduce `max_mel_tokens` (300-400 for real-time)
- ✅ Use GPU with Tensor Cores (A100, RTX 3090+, etc.)

**Infrastructure:**

- ✅ Use load balancer for multiple instances
- ✅ Implement caching for voice features
- ✅ Use CDN for audio delivery (if needed)
- ✅ Monitor GPU utilization
- ✅ Implement rate limiting

**iOS:**

- ✅ Pre-record audio samples (3-5 seconds)
- ✅ Compress audio before upload
- ✅ Cache audio responses (if repeatable)
- ✅ Use background tasks for audio processing
- ✅ Implement audio buffering for smooth playback

#### 3.3 Deployment Options

**Option 1: Cloud Server (Recommended)**

```
AWS / GCP / Azure
├── GPU Instance (g4dn.xlarge or better)
├── FastAPI Server
├── IndexTTS Model
└── Load Balancer
```

**Option 2: Self-Hosted**

```
Your Server
├── NVIDIA GPU
├── Docker Container
├── FastAPI + IndexTTS
└── Nginx Reverse Proxy
```

**Option 3: Serverless (Advanced)**

```
AWS Lambda + ECS / GCP Cloud Run
├── GPU-accelerated containers
├── Cold start considerations
└── Auto-scaling
```

---

## Security & Privacy Considerations

### 1. Voice Data Protection

```python
# Encrypt voice samples before storage
from cryptography.fernet import Fernet

def encrypt_voice_data(audio_bytes: bytes, user_id: str) -> bytes:
    key = get_user_key(user_id)  # Derive from user password
    f = Fernet(key)
    return f.encrypt(audio_bytes)

# Store encrypted, decrypt on-demand
```

### 2. API Authentication

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer

security = HTTPBearer()

@app.post("/api/chat/voice")
async def chat_with_voice(
    request: ChatRequest,
    token: str = Depends(security)
):
    # Verify JWT token
    user_id = verify_token(token)
    if not user_id:
        raise HTTPException(status_code=401)
    # ...
```

### 3. Rate Limiting

```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.post("/api/tts/generate")
@limiter.limit("10/minute")  # 10 requests per minute
async def generate_speech(...):
    # ...
```

---

## Cost Estimation

### Monthly Costs (Example)

**Backend Server (AWS g4dn.xlarge):**

- Instance: ~$500/month (24/7)
- Storage: ~$50/month
- Bandwidth: ~$100/month (depends on usage)
- **Total: ~$650/month**

**LLM API (OpenAI GPT-4):**

- Per token pricing: ~$0.03/1K input, $0.06/1K output
- Estimated: ~$200-500/month (depends on usage)

**Total Estimated: $850-1150/month** for moderate usage

**Optimization:**

- Use GPT-3.5-turbo for most requests (~10x cheaper)
- Use GPT-4 only when needed
- Implement caching for common responses
- Use spot instances for cost savings

---

## Testing Strategy

### 1. Unit Tests

```python
# test_voice_cloning.py
def test_voice_registration():
    # Test voice feature extraction
    pass

def test_tts_generation():
    # Test TTS with sample voice
    pass
```

### 2. Integration Tests

```python
def test_chat_flow():
    # Test full LLM → TTS pipeline
    pass

def test_streaming():
    # Test streaming generation
    pass
```

### 3. Performance Tests

```python
def test_latency():
    # Measure generation time
    start = time.time()
    generate_speech(...)
    assert time.time() - start < 2.0  # < 2 seconds
```

### 4. iOS App Testing

- Test voice recording quality
- Test audio playback
- Test network handling
- Test offline behavior

---

## Advanced Features

### 1. Emotion Control

```swift
// iOS: Allow user to set emotion
struct EmotionSettings {
    let happiness: Float
    let sadness: Float
    let excitement: Float
    // ... other emotions
}

// Backend: Use emotion vectors
tts_model.infer_generator(
    ...,
    emo_vector=[happiness, sadness, excitement, ...],
    emo_alpha=0.8
)
```

### 2. Conversation Context

```python
# Store conversation history per user
conversation_history = {
    user_id: [
        {"role": "user", "content": "..."},
        {"role": "assistant", "content": "..."},
    ]
}

# Use in LLM API call
messages = conversation_history[user_id] + [{"role": "user", "content": new_message}]
```

### 3. Voice Cloning Quality Settings

```python
# Allow users to choose quality vs speed
QUALITY_PROFILES = {
    "fast": {"num_beams": 1, "max_mel_tokens": 300},
    "balanced": {"num_beams": 2, "max_mel_tokens": 500},
    "high_quality": {"num_beams": 3, "max_mel_tokens": 800},
}
```

---

## Troubleshooting

### Common Issues

**1. High Latency**

- ✅ Enable all speed optimizations
- ✅ Use shorter text segments
- ✅ Consider model quantization
- ✅ Use better GPU

**2. Audio Quality Issues**

- ✅ Use longer reference audio (5+ seconds)
- ✅ Ensure clean recording (no background noise)
- ✅ Adjust emotion vectors if needed

**3. iOS Audio Playback Issues**

- ✅ Check sample rate (22050 Hz)
- ✅ Use AVAudioSession correctly
- ✅ Handle interruptions (phone calls, etc.)

**4. API Rate Limits**

- ✅ Implement caching
- ✅ Use rate limiting
- ✅ Queue requests if needed

---

## Next Steps

1. **Phase 1 (Week 1-2):** Build basic API server

   - Implement voice registration
   - Implement basic TTS generation
   - Test with iOS app

2. **Phase 2 (Week 3-4):** Add LLM integration

   - Integrate OpenAI API
   - Implement chat endpoint
   - Add conversation history

3. **Phase 3 (Week 5-6):** Optimize for real-time

   - Apply all speed optimizations
   - Implement streaming
   - Test latency targets

4. **Phase 4 (Week 7-8):** Production readiness
   - Add authentication
   - Add monitoring
   - Deploy to cloud
   - iOS app release

---

## Resources

- **IndexTTS Documentation:** See README.md
- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **iOS AVAudioPlayer:** https://developer.apple.com/documentation/avfaudio
- **OpenAI API:** https://platform.openai.com/docs
- **Deployment Guide:** See DEPLOYMENT_GUIDE.md

---

## Conclusion

Deploying IndexTTS for iOS voice cloning with LLM integration is **feasible** with:

✅ **Backend API approach** (recommended)
✅ **Optimized inference** (< 2 seconds per generation)
✅ **Streaming support** for real-time conversations
✅ **Proper iOS integration** with Swift

**Expected Result:**

- Users can register their voice (one-time, 3-5 seconds)
- Chat with LLM (ChatGPT-style)
- Receive responses in their cloned voice
- **End-to-end latency: < 5 seconds**

This makes it viable for real-time conversational AI applications! 🚀
