# Day 1: Getting Started - Action Items

## 🎯 Today's Goal

Get the backend API server running and test it end-to-end.

---

## ✅ Step-by-Step Checklist

### 1. Test Backend Server (30 minutes)

```bash
# 1. Activate virtual environment
cd /Users/yuyan/BilibiliIndexTTS/index-tts
source .venv/bin/activate

# 2. Install additional dependencies (if needed)
pip install fastapi uvicorn python-multipart openai

# 3. Set OpenAI API key (get from https://platform.openai.com)
export OPENAI_API_KEY="your-api-key-here"

# 4. Start the server
python api_server_example.py
```

**Expected output:**

```
🚀 Starting IndexTTS Voice Cloning API Server...
Loading IndexTTS model...
✅ Model loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**If you get MPS memory error on Mac:**

```bash
# Edit api_server_example.py, change line ~82:
# device = "cpu" if device == "cpu" else None
# OR force CPU:
# tts_model = IndexTTS2(..., device="cpu")
```

---

### 2. Test Health Endpoint (2 minutes)

**In a new terminal:**

```bash
curl http://localhost:8000/
```

**Expected response:**

```json
{
  "status": "online",
  "model_loaded": true,
  "endpoints": {...}
}
```

---

### 3. Register a Voice (5 minutes)

**Prepare a test voice file:**

- Use `examples/voice_01.wav` (already exists)
- Or record your own (3-5 seconds, WAV format, 22050 Hz)

**Register it:**

```bash
# IMPORTANT: Use @ symbol before filename to upload file
curl -X POST "http://localhost:8000/api/voice/register" \
  -F "user_id=test_user" \
  -F "audio=@examples/voice_01.wav"
```

**Note:** The `@` symbol before the filename tells curl to upload the file. Without it, curl sends the filename as a string.

**Expected response:**

```json
{
  "user_id": "test_user",
  "voice_registered": true,
  "message": "Voice registered successfully (X.X seconds)"
}
```

**Verify it worked:**

```bash
ls voices/
# Should see: test_user_voice.wav
```

---

### 4. Test Chat with Voice (5 minutes)

**Send a test message:**

```bash
curl -X POST "http://localhost:8000/api/chat/voice" \
  -H "Content-Type: application/json" \
  -d '{
    "user_message": "Hello! Tell me a joke.",
    "user_id": "test_user",
    "llm_provider": "openai",
    "model": "gpt-3.5-turbo"
  }'
```

**Expected response:**

```json
{
  "text": "Here's a joke...",
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050
}
```

**This takes 2-5 seconds** (GPT + TTS generation)

---

### 5. Test Audio Playback (5 minutes)

**Save and play the audio:**

```bash
# Get the response and save audio_base64 to a file
# Then decode:
echo "UklGRiQAAABXQVZFZm10..." | base64 -d > test_output.wav

# Play it:
# On Mac:
afplay test_output.wav

# Or open in any audio player
```

**You should hear the GPT response in the cloned voice!** 🎉

---

## ✅ Day 1 Success Criteria

- [ ] Backend server starts without errors
- [ ] Health endpoint responds
- [ ] Voice registration works
- [ ] Chat endpoint works (GPT + TTS)
- [ ] Audio plays correctly
- [ ] Total time < 5 seconds per request

---

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError

**Fix:** Activate virtual environment

```bash
source .venv/bin/activate
```

### Issue: MPS Memory Error

**Fix:** Force CPU mode (edit `api_server_example.py` line 82):

```python
tts_model = IndexTTS2(..., device="cpu")
```

### Issue: OpenAI API Key Missing

**Fix:** Set environment variable

```bash
export OPENAI_API_KEY="your-key-here"
```

### Issue: Slow Generation

**Check:** Verify optimizations are active (should be fast with num_beams=1)

---

## 📚 Files to Review

1. **`api_server_example.py`** - Your starting point

   - Review the code
   - Understand the endpoints
   - Customize as needed

2. **`IOS_DEPLOYMENT_GUIDE.md`** - iOS integration guide

   - Read sections about backend API
   - Understand the data flow

3. **`IOS_QUICK_START.md`** - Quick reference
   - Use for testing commands

---

## 🎯 Tomorrow's Preview

**Day 2:** Start iOS project

- Create Xcode project
- Set up basic navigation
- Add microphone permissions
- Create API client class

---

## 💡 Tips

1. **Keep the server running** while developing iOS app
2. **Use TestFlight** for testing on real devices
3. **Start simple** - get MVP working first
4. **Test frequently** - catch issues early

---

**Good luck! You've got this! 🚀**

**Start with step 1 now!**
