# Cloud RTX 4090 Quick Start - Checklist

## ⚡ Quick Setup (2-4 hours)

### ✅ Step 1: Sign Up (10 min)
- [ ] Go to https://vast.ai
- [ ] Sign up (email or Google)
- [ ] Add payment method (credit card/PayPal)

### ✅ Step 2: Rent GPU (5 min)
- [ ] Search: `RTX 4090`
- [ ] Filter: Spot, < $0.50/hour
- [ ] Choose: Cheapest available
- [ ] Click: "Rent"
- [ ] Select: **PyTorch (Vast)** template ⭐ (has PyTorch pre-installed!)
- [ ] Launch instance
- [ ] **Note your IP address** (e.g., `123.45.67.89`)

### ✅ Step 3: Connect (5 min)
- [ ] Click "Open" on instance (Jupyter)
- [ ] Or SSH: `ssh root@YOUR_IP -p PORT`
- [ ] You're connected! ✅

### ✅ Step 4: Install Python (5 min)
```bash
apt update && apt upgrade -y
apt install -y python3.10 python3.10-venv python3-pip git
python3 --version  # Should be 3.10+
```

### ✅ Step 5: Install PyTorch (5 min)
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
nvidia-smi  # Verify GPU is detected
```

### ✅ Step 6: Upload Your Code (20 min)

**From your Mac terminal:**
```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
scp -P YOUR_PORT -r . root@YOUR_IP:/root/index-tts
```

**Replace:**
- `YOUR_PORT` with SSH port from Vast.ai
- `YOUR_IP` with your instance IP

### ✅ Step 7: Install Dependencies (10 min)
```bash
cd /root/index-tts
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn python-multipart openai
pip install transformers accelerate torchaudio librosa omegaconf
apt install -y libsndfile1 ffmpeg
```

### ✅ Step 8: Upload Model Checkpoints (30 min)

**From your Mac:**
```bash
scp -P YOUR_PORT -r checkpoints root@YOUR_IP:/root/index-tts/
```

**Wait for upload to complete** (10-30 minutes, files are large)

### ✅ Step 9: Start Server (5 min)
```bash
cd /root/index-tts
source venv/bin/activate

# Install screen to keep server running
apt install -y screen
screen -S api

# Start server
python api_server_example.py
```

**You should see:**
```
✅ Model loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

**Detach screen:** Press `Ctrl+A`, then `D`

### ✅ Step 10: Test API (5 min)

**From your Mac:**
```bash
# Health check
curl http://YOUR_IP:8000/

# Register voice
curl -X POST "http://YOUR_IP:8000/api/voice/register" \
  -F "user_id=test" \
  -F "audio=@examples/voice_01.wav"

# Generate speech
curl -X POST "http://YOUR_IP:8000/api/tts/generate" \
  -F "text=Hello test" \
  -F "user_id=test"
```

### ✅ Step 11: Update iOS App (5 min)

**Change base URL:**
```swift
let baseURL = "http://YOUR_IP:8000/api"
```

### ✅ Step 12: Configure Firewall (2 min)
```bash
# On cloud instance
ufw allow 8000/tcp
ufw enable
```

---

## 🎯 You're Done!

**Your API is running at:** `http://YOUR_IP:8000`  
**Speed:** 1-3 seconds ✅  
**Cost:** $0.30-0.50/hour (~$18-30/month)

---

## 🐛 Quick Troubleshooting

**Can't connect?**
- Check firewall: `ufw status`
- Verify server running: `screen -r api`

**Slow generation?**
- Check GPU: `nvidia-smi`
- Verify FP16 enabled in code

**Server stopped?**
- Reattach: `screen -r api`
- Restart: `python api_server_example.py`

---

## 📚 Full Guide

See `CLOUD_SETUP_GUIDE.md` for detailed instructions.

---

**Ready to start? Begin with Step 1!** 🚀

