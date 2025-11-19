# Cloud Spot RTX 4090 Setup Guide - Step by Step

## 🎯 Goal

Deploy IndexTTS API on cloud spot RTX 4090 for 1-3 second generation speed.

**Estimated Time:** 2-4 hours  
**Cost:** $0.30-0.50/hour (~$18-30/month if used 2 hours/day)

---

## 📋 Prerequisites

- Credit card or PayPal account
- Your IndexTTS code ready (on your Mac)
- Basic terminal/command line knowledge

---

## Step 1: Sign Up for Vast.ai (10 minutes)

### 1.1 Create Account

1. **Go to:** https://vast.ai
2. **Click:** "Sign Up" (top right)
3. **Choose:** Sign up with email or Google
4. **Verify email** if needed

### 1.2 Add Payment Method

1. **Click:** Your profile (top right)
2. **Go to:** "Billing" or "Payment Methods"
3. **Add:** Credit card or PayPal
4. **Verify:** Payment method is active

**Note:** You only pay for what you use. No upfront cost.

---

## Step 2: Find RTX 4090 Spot Instance (5 minutes)

### 2.1 Search for GPU

1. **On Vast.ai homepage**, you'll see a search interface
2. **In search box**, type: `RTX 4090`
3. **Click:** "Search" or press Enter

### 2.2 Filter Results

**Apply these filters:**

- ✅ **GPU:** RTX 4090 (24GB)
- ✅ **Type:** Spot (cheaper than on-demand)
- ✅ **Price:** < $0.50/hour
- ✅ **Availability:** Available now

**Sort by:** Price (lowest first)

### 2.3 Choose an Instance

**Look for:**

- ✅ Price: $0.30-0.50/hour
- ✅ GPU: RTX 4090 (24GB)
- ✅ RAM: 32GB+ (recommended)
- ✅ Storage: 50GB+ (for model files)
- ✅ Location: Closest to you (lower latency)
- ✅ Uptime: High (99%+)

**Good example listing:**

```
RTX 4090 (24GB)
RAM: 64GB
Storage: 100GB SSD
Price: $0.35/hour
Location: US East
Uptime: 99.8%
```

**Click:** "Rent" button on your chosen instance

---

## Step 3: Configure Instance (5 minutes)

### 3.1 Choose Template

**Best Options (in order):**

1. **PyTorch (Vast)** ⭐ **RECOMMENDED**

   - ✅ Has PyTorch pre-installed (saves setup time!)
   - ✅ Supports both SSH and Jupyter
   - ✅ Optimized for deep learning

2. **Ubuntu 22.04 VM**

   - ✅ Clean Ubuntu environment
   - ✅ Full control
   - ✅ Good for custom setups

3. **Jupyter Template**
   - ✅ Easy web interface
   - ✅ Good for beginners
   - ⚠️ May need more setup

**Recommendation:** Choose **PyTorch (Vast)** - it has PyTorch pre-installed which saves 10-15 minutes of setup time!

### 3.2 Configure Settings

**Settings to check:**

- ✅ **Image:** Ubuntu 22.04 or 20.04 (recommended)
- ✅ **Storage:** 100GB+ (model files are ~10GB)
- ✅ **Auto-shutdown:** Disable (or set to 24 hours)
- ✅ **Public IP:** Enable (needed for API access)

### 3.3 Launch Instance

1. **Click:** "Create" or "Launch"
2. **Wait:** 2-5 minutes for instance to start
3. **Note:** The instance IP address (you'll need this)

**You'll see:**

- Instance ID
- Public IP address (e.g., `123.45.67.89`)
- SSH connection details
- Jupyter notebook URL (if using Jupyter)

---

## Step 4: Connect to Instance (10 minutes)

### Option A: Using Jupyter (Easier)

1. **Click:** "Open" or "Connect" on your instance
2. **You'll see:** Jupyter notebook interface in browser
3. **Click:** "New" → "Terminal" (to open command line)

### Option B: Using SSH (More Control)

1. **Copy SSH command** from Vast.ai (looks like):
   ```bash
   ssh root@123.45.67.89 -p 12345
   ```
2. **Open terminal** on your Mac
3. **Paste and run** the SSH command
4. **Accept** host key if prompted
5. **You're now connected!**

---

## Step 5: Install Dependencies (15 minutes)

### 5.1 Update System

```bash
apt update && apt upgrade -y
```

### 5.2 Install Python and Tools

```bash
# Install Python 3.10+
apt install -y python3.10 python3.10-venv python3-pip git wget curl

# Verify Python version
python3 --version  # Should be 3.10 or higher
```

### 5.3 Install CUDA (if not pre-installed)

**Check if CUDA is installed:**

```bash
nvidia-smi
```

**If you see GPU info, CUDA is installed!** ✅  
**If not, install:**

```bash
# Install CUDA toolkit
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2204/x86_64/cuda-keyring_1.1-1_all.deb
dpkg -i cuda-keyring_1.1-1_all.deb
apt update
apt install -y cuda-toolkit-12-0
```

---

## Step 6: Upload Your IndexTTS Code (20 minutes)

### Option A: Using Git (Recommended)

**If your code is on GitHub:**

```bash
# Clone your repository
cd /root
git clone https://github.com/your-username/index-tts.git
cd index-tts
```

**If not on GitHub, use Option B:**

### Option B: Using SCP (From Your Mac)

**On your Mac terminal:**

```bash
# Navigate to your project directory
cd /Users/yuyan/BilibiliIndexTTS/index-tts

# Upload entire project (replace with your instance IP and port)
scp -P 12345 -r . root@123.45.67.89:/root/index-tts
```

**Replace:**

- `12345` with your SSH port
- `123.45.67.89` with your instance IP

### Option C: Using Jupyter File Upload

1. **In Jupyter**, click "Upload" button
2. **Select** your project files
3. **Upload** them to `/root/index-tts/`

---

## Step 7: Set Up Python Environment (10 minutes)

### 7.1 Create Virtual Environment

```bash
cd /root/index-tts
python3 -m venv venv
source venv/bin/activate
```

### 7.2 Install PyTorch with CUDA

```bash
# Install PyTorch with CUDA 12.1 support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

### 7.3 Install IndexTTS Dependencies

```bash
# Install from requirements if you have one
pip install -r requirements.txt

# Or install manually
pip install fastapi uvicorn python-multipart openai
pip install transformers accelerate
pip install torchaudio librosa soundfile
pip install omegaconf
pip install flash-attn --no-build-isolation  # Optional, for acceleration
```

### 7.4 Install Other Dependencies

```bash
# Install system dependencies
apt install -y libsndfile1 ffmpeg
```

---

## Step 8: Upload Model Checkpoints (30 minutes)

### 8.1 From Your Mac, Upload Checkpoints

**On your Mac terminal:**

```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts

# Upload checkpoints directory
scp -P 12345 -r checkpoints root@123.45.67.89:/root/index-tts/
```

**This will take 10-30 minutes** (model files are large ~5-10GB)

### 8.2 Verify Upload

**On cloud instance:**

```bash
cd /root/index-tts
ls -lh checkpoints/
# Should see: config.yaml, gpt.pth, s2mel.pth, etc.
```

---

## Step 9: Configure API Server (10 minutes)

### 9.1 Edit API Server File

```bash
cd /root/index-tts
nano api_server_example.py
```

**Or use Jupyter to edit the file**

### 9.2 Update Configuration

**Find this section (around line 83):**

```python
tts_model = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=True,  # Enable FP16 for ~2x speedup
    use_accel=True,  # Enable Flash Attention if available (~20-50% speedup)
    use_cuda_kernel=True,  # Enable CUDA kernels if available (~10-30% speedup)
)
```

**Change to (for cloud):**

```python
tts_model = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=True,  # ✅ Enable FP16 on RTX 4090
    use_accel=True,  # ✅ Enable Flash Attention
    use_cuda_kernel=True,  # ✅ Enable CUDA kernels
    device="cuda:0",  # ✅ Explicitly use GPU
)
```

**Save and exit:** `Ctrl+X`, then `Y`, then `Enter`

---

## Step 10: Start API Server (5 minutes)

### 10.1 Start Server

```bash
cd /root/index-tts
source venv/bin/activate

# Start the server
python api_server_example.py
```

**You should see:**

```
Loading IndexTTS model...
✅ Model loaded successfully!
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### 10.2 Keep Server Running

**Important:** The server will stop if you close the terminal!

**Option A: Use `screen` (Recommended)**

```bash
# Install screen
apt install -y screen

# Start a screen session
screen -S api

# Start server
cd /root/index-tts
source venv/bin/activate
python api_server_example.py

# Detach: Press Ctrl+A, then D
# Reattach: screen -r api
```

**Option B: Use `nohup`**

```bash
cd /root/index-tts
source venv/bin/activate
nohup python api_server_example.py > api.log 2>&1 &

# Check logs
tail -f api.log
```

---

## Step 11: Test API Server (10 minutes)

### 11.1 Test from Cloud Instance

**In another terminal/SSH session:**

```bash
# Health check
curl http://localhost:8000/

# Should return:
# {"status":"online","model_loaded":true,...}
```

### 11.2 Test from Your Mac

**On your Mac terminal:**

```bash
# Replace with your instance IP
curl http://123.45.67.89:8000/

# If it doesn't work, check firewall settings
```

### 11.3 Test Voice Registration

**On your Mac:**

```bash
# Register a voice
curl -X POST "http://123.45.67.89:8000/api/voice/register" \
  -F "user_id=test_user" \
  -F "audio=@examples/voice_01.wav"
```

### 11.4 Test TTS Generation

```bash
# Generate speech
curl -X POST "http://123.45.67.89:8000/api/tts/generate" \
  -F "text=Hello, this is a test" \
  -F "user_id=test_user"
```

**Expected response:**

```json
{
  "audio_base64": "UklGRiQAAABXQVZFZm10...",
  "sample_rate": 22050,
  "duration": 2.5
}
```

---

## Step 12: Configure Firewall (5 minutes)

### 12.1 Allow Port 8000

**On cloud instance:**

```bash
# Ubuntu/Debian
ufw allow 8000/tcp
ufw enable

# Or if using iptables
iptables -A INPUT -p tcp --dport 8000 -j ACCEPT
```

### 12.2 Check Vast.ai Firewall

**In Vast.ai dashboard:**

1. **Go to:** Your instance
2. **Check:** "Firewall" or "Security" settings
3. **Allow:** Port 8000 (TCP)

---

## Step 13: Update iOS App (5 minutes)

### 13.1 Update Base URL

**In your iOS app code:**

```swift
// Change from:
let baseURL = "https://api.elevenlabs.io/v1"

// To:
let baseURL = "http://123.45.67.89:8000/api"  // Your cloud instance IP
```

### 13.2 Test from iOS

1. **Run your iOS app**
2. **Register a voice** (upload audio)
3. **Generate speech** (test TTS)
4. **Verify:** Audio plays correctly

---

## Step 14: Monitor Usage and Costs (Ongoing)

### 14.1 Check Usage on Vast.ai

1. **Go to:** Vast.ai dashboard
2. **Click:** "Billing" or "Usage"
3. **See:** Hours used, cost

### 14.2 Set Budget Alerts

**In Vast.ai:**

1. **Go to:** Settings → Billing
2. **Set:** Monthly budget limit
3. **Enable:** Email alerts

### 14.3 Stop Instance When Not Using

**To save money:**

```bash
# In Vast.ai dashboard, click "Stop" on your instance
# Or use API to stop programmatically
```

**Note:** You only pay for running time!

---

## 🐛 Troubleshooting

### Issue: "Connection refused" from Mac

**Solutions:**

1. **Check firewall:** `ufw status` (should allow port 8000)
2. **Check server is running:** `ps aux | grep python`
3. **Check IP address:** Make sure you're using the public IP
4. **Try from cloud instance:** `curl http://localhost:8000/`

### Issue: "CUDA out of memory"

**Solutions:**

1. **Reduce batch size** in API code
2. **Use smaller segments:** `max_text_tokens_per_segment=60`
3. **Restart instance** (may have other processes using GPU)

### Issue: "Model not found"

**Solutions:**

1. **Check path:** `ls -lh checkpoints/`
2. **Verify upload:** Make sure all files uploaded
3. **Check permissions:** `chmod -R 755 checkpoints/`

### Issue: Server stops when SSH disconnects

**Solution:** Use `screen` or `nohup` (see Step 10.2)

### Issue: Slow generation (> 5 seconds)

**Solutions:**

1. **Check GPU usage:** `nvidia-smi` (should show high usage)
2. **Verify FP16 enabled:** Check `use_fp16=True`
3. **Check instance specs:** Make sure it's RTX 4090
4. **Restart server:** Sometimes helps

---

## ✅ Success Checklist

- [ ] Vast.ai account created
- [ ] RTX 4090 instance rented
- [ ] Connected via SSH/Jupyter
- [ ] Python and dependencies installed
- [ ] IndexTTS code uploaded
- [ ] Model checkpoints uploaded
- [ ] API server started
- [ ] Health check works
- [ ] Voice registration works
- [ ] TTS generation works
- [ ] iOS app connected
- [ ] Generation speed: 1-3 seconds ✅

---

## 📊 Expected Performance

**With RTX 4090:**

- **Generation time:** 1-3 seconds for 30-second audio
- **Quality:** High (same as ElevenLabs)
- **Cost:** $0.30-0.50/hour
- **Monthly (2 hours/day):** $18-30

---

## 💰 Cost Management: Stop/Start Instance

### ⚠️ **IMPORTANT: Stop When Not Using!**

**You pay $0.366/hour** while the instance is running, even if you're not using it!

**Cost examples:**

- Running 24/7: **$262/month** ❌ (expensive!)
- Running 2 hours/day: **$22/month** ✅ (reasonable)
- Running only when needed: **$5-15/month** ✅✅ (best!)

---

### How to Stop Instance

**Method 1: Vast.ai Dashboard (Easiest)**

1. **Go to:** Vast.ai dashboard → Instances
2. **Click:** Your instance
3. **Click:** "Stop" or "Shutdown" button
4. **Confirm:** Instance stops, billing stops ✅

**Method 2: From Terminal (If Connected)**

```bash
# Graceful shutdown
shutdown -h now

# Or just stop (can restart later)
# Use Vast.ai dashboard to stop
```

**What happens:**

- ✅ Billing **stops immediately**
- ✅ Your data is **saved** (code, checkpoints)
- ✅ Can **restart anytime**
- ⚠️ API server **stops** (need to restart when you start instance)

---

### How to Start Instance Again

**When you need to use it:**

1. **Go to:** Vast.ai dashboard → Instances
2. **Click:** Your stopped instance
3. **Click:** "Start" or "Resume" button
4. **Wait:** 2-5 minutes for instance to start
5. **Reconnect:** SSH or web terminal
6. **Restart API server:**
   ```bash
   cd /root/index-tts
   source venv/bin/activate
   screen -r api  # If you used screen before
   # Or start fresh:
   screen -S api
   python api_server_example.py
   ```

**What's preserved:**

- ✅ Your code (still in `/root/index-tts`)
- ✅ Model checkpoints (still in `checkpoints/`)
- ✅ Virtual environment (still works)
- ⚠️ API server (need to restart manually)

---

### Best Practices

**Daily Usage Pattern:**

1. **Morning:** Start instance (2-5 min wait)
2. **Use:** Run API, test, develop
3. **Evening:** Stop instance (saves money!)
4. **Next day:** Start again when needed

**Cost Savings:**

- Running 8 hours/day: $88/month
- Running 2 hours/day: $22/month
- Running only when needed: $5-15/month

**Pro Tip:** Set a reminder to stop instance when done!

---

### Auto-Stop Settings

**You can configure auto-stop:**

1. **In Vast.ai**, when creating instance:

   - Set "Auto-shutdown" to specific hours
   - Example: Auto-stop after 2 hours of inactivity

2. **Or manually stop** when done (more control)

---

### Monitor Your Costs

**Check usage in Vast.ai:**

1. **Go to:** Dashboard → Billing
2. **See:** Hours used, cost
3. **Set:** Budget alerts (if available)

**Calculate cost:**

- Hours used × $0.366/hour = Total cost
- Example: 60 hours/month × $0.366 = $22/month

---

## 💰 Cost Management Tips

1. **Stop instance when not using** (saves money) ⭐ **MOST IMPORTANT**
2. **Use spot instances** (cheaper than on-demand)
3. **Monitor usage** (set budget alerts)
4. **Optimize API** (cache voice features, batch requests)
5. **Start only when needed** (don't leave running 24/7)

---

## 🎯 Next Steps

1. **Test thoroughly** - Make sure everything works
2. **Monitor costs** - Track actual usage
3. **Optimize** - Apply all speed optimizations
4. **Scale** - Add more instances if needed

---

## 📚 Additional Resources

- **Vast.ai Docs:** https://vast.ai/docs
- **API Server Code:** `api_server_example.py`
- **iOS Integration:** `IOS_DEPLOYMENT_GUIDE.md`
- **Troubleshooting:** Check logs with `tail -f api.log`

---

## ✅ You're Done!

Your IndexTTS API is now running on cloud RTX 4090 with **1-3 second generation speed** (same as ElevenLabs)!

**Cost:** $18-30/month (vs $22-330/month for ElevenLabs)  
**Speed:** 1-3 seconds ✅  
**Quality:** High ✅

**Enjoy your fast, cost-effective voice cloning API!** 🚀
