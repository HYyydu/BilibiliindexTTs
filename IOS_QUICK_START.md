# iOS Voice Cloning - Quick Start Guide

## 🎯 Goal

Create an iOS app where users can chat with an LLM (like ChatGPT) using their own cloned voice.

---

## 📋 Architecture Overview

```
┌──────────────┐
│   iOS App    │  ← User records voice, chats with LLM
└──────┬───────┘
       │ HTTP/JSON
       │
┌──────▼──────────────────┐
│  FastAPI Backend        │  ← Your Python server
│  ┌────────────────────┐ │
│  │ LLM (OpenAI API)   │ │  ← Gets text responses
│  └──────────┬─────────┘ │
│             │            │
│  ┌──────────▼─────────┐ │
│  │ IndexTTS Service   │ │  ← Converts text → voice
│  └────────────────────┘ │
└─────────────────────────┘
```

**Key Insight:** You run IndexTTS on a server (not on iOS), and iOS app communicates via API.

---

## ✅ Why This Works

1. **IndexTTS runs on server** (needs GPU, ~5-10GB model)
2. **iOS app sends/receives audio** via HTTP API
3. **Server handles heavy computation** (LLM + TTS)
4. **Real-time is achievable** with optimizations (< 5 seconds end-to-end)

---

## 🚀 Quick Start (3 Steps)

### Step 1: Start Backend Server

```bash
# Install dependencies
pip install fastapi uvicorn python-multipart openai

# Set OpenAI API key
export OPENAI_API_KEY="your-api-key-here"

# Run the example server
python api_server_example.py
```

Server will start at `http://localhost:8000`

**Test it:**

```bash
curl http://localhost:8000/
```

---

### Step 2: Register a Voice (iOS or curl)

**Using curl (for testing):**

```bash
curl -X POST "http://localhost:8000/api/voice/register" \
  -F "user_id=test_user" \
  -F "audio=@path/to/your/voice.wav"
```

**Using iOS (Swift):**

```swift
// See IOS_DEPLOYMENT_GUIDE.md for full Swift code
let audioData = try Data(contentsOf: voiceURL)
// Upload to /api/voice/register
```

**Requirements:**

- Audio file: WAV format, 22050 Hz sample rate
- Duration: 3-5 seconds recommended
- Quality: Clear, no background noise

---

### Step 3: Chat with Voice

**Using curl:**

```bash
curl -X POST "http://localhost:8000/api/chat/voice" \
  -H "Content-Type: application/json" \
  -d '{
    "user_message": "Hello, tell me a joke!",
    "user_id": "test_user",
    "llm_provider": "openai",
    "model": "gpt-3.5-turbo"
  }'
```

**Response:**

```json
{
  "text": "Here's a joke...",
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050
}
```

**iOS Implementation:**

```swift
// Decode audio_base64 and play
let audioData = Data(base64Encoded: response.audio_base64)!
let audioURL = saveToTempFile(audioData)
playAudio(url: audioURL)
```

---

## 📱 iOS App Flow

### 1. Voice Registration (One-Time)

```
User → Record 3-5 seconds → Upload to /api/voice/register
```

### 2. Chat Flow (Every Message)

```
User types message
    ↓
iOS app → POST /api/chat/voice
    ↓
Server: LLM (OpenAI) → Gets text response
    ↓
Server: IndexTTS → Converts text to voice
    ↓
Server → Returns {text, audio_base64}
    ↓
iOS app → Decodes audio → Plays audio
```

---

## ⚡ Performance Expectations

| Metric             | Target      | Current (Optimized)              |
| ------------------ | ----------- | -------------------------------- |
| Voice Registration | < 5 sec     | ✅ 2-3 sec                       |
| TTS Generation     | < 2 sec     | ✅ 1-2 sec                       |
| LLM Response       | < 3 sec     | ✅ 1-3 sec (depends on provider) |
| **Total (Chat)**   | **< 5 sec** | **✅ 3-5 sec**                   |

**After optimizations (see SPEED_OPTIMIZATION_EVALUATION.md):**

- ✅ Use `infer_fast()` method
- ✅ Set `num_beams=1` (greedy decoding)
- ✅ Enable FP16 precision
- ✅ Use shorter segments (60-80 tokens)

---

## 🛠️ Key Files

1. **`api_server_example.py`** - Ready-to-use FastAPI server
2. **`IOS_DEPLOYMENT_GUIDE.md`** - Complete implementation guide
3. **`SPEED_OPTIMIZATION_EVALUATION.md`** - How to optimize for speed
4. **`PERFORMANCE_ANALYSIS.md`** - Understanding bottlenecks

---

## 📝 Implementation Checklist

### Backend (Week 1)

- [ ] Install dependencies (`fastapi`, `uvicorn`, `openai`)
- [ ] Test `api_server_example.py` locally
- [ ] Set up OpenAI API key
- [ ] Test voice registration endpoint
- [ ] Test chat endpoint

### iOS App (Week 2)

- [ ] Set up iOS project
- [ ] Implement voice recording (AVAudioRecorder)
- [ ] Implement voice registration API call
- [ ] Implement chat UI
- [ ] Implement chat API call
- [ ] Implement audio playback (AVAudioPlayer)

### Optimization (Week 3)

- [ ] Apply speed optimizations (see SPEED_OPTIMIZATION_EVALUATION.md)
- [ ] Test latency targets (< 5 seconds)
- [ ] Implement caching for voice features
- [ ] Add error handling

### Production (Week 4)

- [ ] Deploy server to cloud (AWS/GCP/Azure)
- [ ] Add authentication (JWT tokens)
- [ ] Add rate limiting
- [ ] Set up monitoring
- [ ] Test with real users

---

## 💡 Pro Tips

### 1. Voice Quality

- ✅ Use 3-5 second samples (best quality)
- ✅ Clear audio, no background noise
- ✅ Normal speaking pace
- ✅ 22050 Hz sample rate

### 2. Speed Optimization

- ✅ Use `infer_fast()` (already in example)
- ✅ Set `num_beams=1` (greedy decoding)
- ✅ Use `max_text_tokens_per_segment=60-80`
- ✅ Enable FP16 if GPU supports it

### 3. Cost Optimization

- ✅ Use `gpt-3.5-turbo` instead of `gpt-4` (10x cheaper)
- ✅ Cache common LLM responses
- ✅ Use shorter LLM responses (`max_tokens=500`)

### 4. User Experience

- ✅ Show loading indicator during generation
- ✅ Stream audio if possible (see IOS_DEPLOYMENT_GUIDE.md)
- ✅ Handle network errors gracefully
- ✅ Cache audio responses locally

---

## 🔧 Troubleshooting

### Server won't start

```bash
# Check model files exist
ls checkpoints/gpt.pth checkpoints/config.yaml

# Check dependencies
pip install fastapi uvicorn python-multipart openai torch torchaudio
```

### Slow generation

- ✅ Check GPU is being used (look for "cuda" in logs)
- ✅ Enable FP16: `use_fp16=True`
- ✅ Use `infer_fast()` method
- ✅ Set `num_beams=1`

### iOS can't connect

- ✅ Check server URL (use IP address, not localhost)
- ✅ Check CORS settings in FastAPI
- ✅ Test with curl first

### Audio quality issues

- ✅ Use longer reference audio (5+ seconds)
- ✅ Check audio format (WAV, 22050 Hz)
- ✅ Reduce background noise

---

## 📚 Next Steps

1. **Read:** `IOS_DEPLOYMENT_GUIDE.md` for full implementation details
2. **Test:** Run `api_server_example.py` and test with curl
3. **Build:** iOS app following the guide
4. **Optimize:** Apply speed optimizations
5. **Deploy:** Move to production server

---

## 🎉 Expected Result

**User Experience:**

1. User records 3-5 seconds of their voice (one-time setup)
2. User types a message: "Tell me about AI"
3. LLM responds: "AI is..."
4. **User hears LLM response in their own cloned voice** 🎤
5. Total time: **3-5 seconds**

**This makes personalized AI assistants possible!** 🚀

---

## ❓ FAQ

**Q: Can I run this on iOS directly?**  
A: Not recommended. Model is too large (~5-10GB) and requires GPU. Use backend API approach.

**Q: How much does it cost?**  
A: Server: ~$500-1000/month (GPU instance). LLM API: ~$200-500/month (depends on usage).

**Q: Is it real-time?**  
A: Yes, with optimizations: < 5 seconds end-to-end latency.

**Q: Can I use other LLMs?**  
A: Yes! Modify `get_llm_response()` to support Anthropic, local LLMs, etc.

**Q: Privacy concerns?**  
A: Voice samples stored on server. Can encrypt at rest. See IOS_DEPLOYMENT_GUIDE.md for security recommendations.

---

## 🆘 Need Help?

- See `IOS_DEPLOYMENT_GUIDE.md` for detailed implementation
- See `SPEED_OPTIMIZATION_EVALUATION.md` for performance tuning
- See `PERFORMANCE_ANALYSIS.md` for understanding bottlenecks
- Check IndexTTS GitHub issues for model-specific questions

---

**Good luck building your voice cloning app! 🚀**
