# Quick Start: IndexTTS API on Mac (Replace ElevenLabs)

## 🎯 Goal

Run IndexTTS as an API server on your Mac to replace ElevenLabs API in your iOS app.

---

## ⚡ Quick Start (5 Minutes)

### Step 1: Start the API Server

```bash
# Navigate to project
cd /Users/yuyan/BilibiliIndexTTS/index-tts

# Activate virtual environment (if you have one)
source .venv/bin/activate  # or: python -m venv .venv && source .venv/bin/activate

# Install dependencies
pip install fastapi uvicorn python-multipart openai

# Start server (CPU mode for 8GB Mac - more stable)
python api_server_example.py
```

**Or with CPU mode explicitly:**

```bash
# Edit api_server_example.py line 83, change to:
tts_model = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    device="cpu",  # Force CPU mode
    use_fp16=False,  # No FP16 on CPU
)
```

### Step 2: Test the API

**In a new terminal:**

```bash
# Health check
curl http://localhost:8000/

# Register a voice
curl -X POST "http://localhost:8000/api/voice/register" \
  -F "user_id=test_user" \
  -F "audio=@examples/voice_01.wav"

# Generate speech
curl -X POST "http://localhost:8000/api/tts/generate" \
  -F "text=Hello, this is a test of the voice cloning system" \
  -F "user_id=test_user"
```

### Step 3: Update Your iOS App

**Change the API URL in your iOS code:**

```swift
// Before (ElevenLabs):
let baseURL = "https://api.elevenlabs.io/v1"

// After (Your IndexTTS API):
let baseURL = "http://localhost:8000/api"  // For local testing
// Or: "http://your-mac-ip:8000/api"  // For iOS device on same network
```

**That's it!** Your iOS app will now use IndexTTS instead of ElevenLabs.

---

## 📱 Testing from iOS Device

### Option 1: Same Network (Easiest)

1. **Find your Mac's IP address:**
   ```bash
   ifconfig | grep "inet " | grep -v 127.0.0.1
   # Example output: inet 192.168.1.100
   ```

2. **Update iOS app:**
   ```swift
   let baseURL = "http://192.168.1.100:8000/api"  // Your Mac's IP
   ```

3. **Make sure Mac firewall allows connections:**
   ```bash
   # System Settings → Network → Firewall → Allow incoming connections
   ```

### Option 2: ngrok (For Testing Remotely)

```bash
# Install ngrok: https://ngrok.com/
ngrok http 8000

# Use the ngrok URL in iOS app:
# Example: https://abc123.ngrok.io/api
```

---

## ⚙️ Performance Optimization for Mac

### For 8GB Mac (Your Current Setup)

**Use CPU mode** - it's more stable:

```python
# In api_server_example.py, modify startup:
tts_model = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    device="cpu",  # Force CPU
    use_fp16=False,
    use_accel=False,  # Not available on CPU
    use_cuda_kernel=False,  # Not available on CPU
)
```

**Expected performance:**
- Generation time: 20-40 seconds for 30-second audio
- Quality: High (same as GPU)
- Stability: ✅ Very stable

### For 16GB+ Mac

**Use MPS (GPU) mode:**

```python
# Default - will auto-detect MPS
tts_model = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=False,  # FP16 disabled on MPS automatically
    use_accel=False,  # Not available on MPS
    use_cuda_kernel=False,  # Not available on MPS
)
```

**Expected performance:**
- Generation time: 10-20 seconds for 30-second audio
- Quality: High
- Stability: ⚠️ May OOM with 8GB, stable with 16GB+

---

## 🔧 API Endpoints Reference

### 1. Health Check

```http
GET http://localhost:8000/
```

**Response:**
```json
{
  "status": "online",
  "model_loaded": true,
  "endpoints": {
    "register_voice": "/api/voice/register",
    "generate_speech": "/api/tts/generate",
    "chat_with_voice": "/api/chat/voice"
  }
}
```

### 2. Register Voice

```http
POST http://localhost:8000/api/voice/register
Content-Type: multipart/form-data

user_id: test_user
audio: [WAV file, 3-5 seconds recommended]
```

**Response:**
```json
{
  "user_id": "test_user",
  "voice_registered": true,
  "message": "Voice registered successfully (3.5 seconds)"
}
```

### 3. Generate Speech

```http
POST http://localhost:8000/api/tts/generate
Content-Type: application/x-www-form-urlencoded

text=Hello, this is a test&user_id=test_user
```

**Response:**
```json
{
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050,
  "duration": 3.5,
  "text_length": 25
}
```

### 4. Chat with Voice (LLM + TTS)

```http
POST http://localhost:8000/api/chat/voice
Content-Type: application/json

{
  "user_message": "Tell me a joke",
  "user_id": "test_user",
  "llm_provider": "openai",
  "model": "gpt-3.5-turbo"
}
```

**Response:**
```json
{
  "text": "Why did the chicken cross the road?",
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050
}
```

---

## 🐛 Troubleshooting

### Issue: "MPS backend out of memory"

**Solution:** Use CPU mode (see above)

```python
device="cpu"
```

### Issue: "Connection refused" from iOS

**Solutions:**
1. Check Mac firewall settings
2. Use Mac's IP address (not localhost)
3. Make sure both devices on same network
4. Check server is running: `curl http://localhost:8000/`

### Issue: Slow generation (30-60 seconds)

**This is normal for 8GB Mac!** Options:
1. ✅ Accept it (still works, just slower)
2. ✅ Upgrade to 16GB Mac (2-3x faster)
3. ✅ Use cloud GPU server (2-5 seconds)
4. ✅ Build desktop PC with GPU (1-3 seconds)

### Issue: "OPENAI_API_KEY not set"

**Only needed for `/api/chat/voice` endpoint:**

```bash
export OPENAI_API_KEY="your-key-here"
```

Or skip LLM integration and just use `/api/tts/generate`.

---

## 📊 Performance Expectations

| Mac Configuration | Generation Time (30s audio) | Suitable for API? |
|-------------------|----------------------------|-------------------|
| **8GB M3 (CPU)** | 20-40 seconds | ⚠️ Slow, but works |
| **16GB M3 (MPS)** | 10-20 seconds | ✅ Acceptable |
| **24GB M3 (MPS)** | 8-15 seconds | ✅ Good |

**For production API, consider:**
- Cloud GPU server (AWS, GCP) - 2-5 seconds
- Desktop PC with RTX 4070+ - 1-3 seconds

---

## 🚀 Next Steps

1. **Test locally** - Make sure it works on your Mac
2. **Test from iOS** - Update your app to use your server
3. **Optimize** - Apply speed optimizations (see `HARDWARE_RECOMMENDATIONS.md`)
4. **Deploy** - Move to cloud or better hardware for production

---

## 📚 Related Documents

- **Full API Guide:** `IOS_DEPLOYMENT_GUIDE.md`
- **Hardware Recommendations:** `HARDWARE_RECOMMENDATIONS.md`
- **Replacing ElevenLabs:** `REPLACING_ELEVENLABS_API.md`
- **Speed Optimizations:** `SPEED_OPTIMIZATION_EVALUATION.md`

---

## ✅ Summary

**Yes, you can replace ElevenLabs API with IndexTTS on your Mac!**

**Current setup (8GB Mac):**
- ✅ Works, but slow (20-40 seconds)
- ✅ High quality voice cloning
- ✅ Free (your hardware)
- ✅ Full privacy

**With upgrades:**
- 16GB Mac: 10-20 seconds (acceptable)
- RTX 4070 PC: 2-5 seconds (matches ElevenLabs!)

**Start now:**
```bash
python api_server_example.py
```

Then update your iOS app to point to `http://your-mac-ip:8000/api` instead of ElevenLabs! 🚀

