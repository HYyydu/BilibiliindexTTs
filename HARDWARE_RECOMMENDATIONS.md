# Hardware Recommendations for IndexTTS Performance

## 🎯 Your Current Setup

- **Device:** MacBook Pro 14-inch, Nov 2023
- **Chip:** Apple M3
- **Memory:** 8 GB (⚠️ **This is the main bottleneck**)
- **GPU:** MPS (Metal Performance Shaders) - shared memory with system RAM

---

## ❌ Why It's Slow on Your Mac

### 1. **Memory Constraint (Primary Issue)** 🔴

| Component        | Memory Needed | Your Available     |
| ---------------- | ------------- | ------------------ |
| Model Loading    | ~3-4 GB       | 8 GB total         |
| Inference Buffer | ~2-3 GB       | Shared with system |
| System + Apps    | ~2-3 GB       | -                  |
| **Total Needed** | **~8-10 GB**  | **8 GB** ❌        |

**Problem:** MPS uses **shared memory** with your system RAM. With only 8GB total:

- Model barely fits in memory
- System constantly swapping to disk (very slow)
- Memory pressure causes throttling

### 2. **MPS Performance Limitations** 🟡

- MPS (Apple GPU) is **slower than CUDA** for deep learning
- No FP16 acceleration on MPS (FP16 is disabled automatically)
- Memory management less efficient than CUDA
- ~2-5x slower than equivalent NVIDIA GPU

### 3. **Model Architecture** 🟡

- Large model (24 layers, 1280 dims)
- Autoregressive generation (sequential, can't parallelize)
- Already optimized with `num_beams=1` (3x speedup)

---

## ✅ Software Optimizations (Try These First!)

### Before Upgrading Hardware, Try These:

#### 1. **Use CPU Mode** (More Stable on 8GB Mac)

```bash
# Start WebUI with CPU mode
python webui.py --cpu
```

**Why:** CPU mode uses system RAM more efficiently than MPS on 8GB Macs.

**Expected:** 2-3x slower than MPS, but more stable (no OOM errors).

#### 2. **Use `infer_fast()` Method**

```python
# In your code, use infer_fast() instead of infer()
tts.infer_fast(
    audio_prompt="voice.wav",
    text=long_text,
    output_path="output.wav",
    max_text_tokens_per_segment=60,  # Smaller segments
    segments_bucket_max_size=2,  # Smaller batches for 8GB
)
```

**Expected:** 2-10x faster for long texts.

#### 3. **Reduce Memory Usage**

```python
# Process shorter segments
tts.infer_fast(
    ...,
    max_text_tokens_per_segment=60,  # Reduce from 120
    segments_bucket_max_size=2,  # Reduce from 4
    max_mel_tokens=400,  # Reduce from 600/1500
)
```

#### 4. **Close Other Apps**

- Close browser tabs
- Close video editors, games, etc.
- Free up as much RAM as possible

---

## 💰 Hardware Upgrade Recommendations

### Option 1: **More RAM (Recommended)** ⭐⭐⭐

**Upgrade to:** MacBook Pro with **16 GB or 24 GB RAM**

**Cost:** ~$200-400 (if buying new) or upgrade existing if possible

**Impact:**

- ✅ **2-3x faster** (no memory swapping)
- ✅ More stable (no OOM errors)
- ✅ Can use MPS effectively
- ✅ Better multitasking

**Best Value:** 16 GB is the sweet spot. 24 GB is overkill unless you do heavy video editing.

**Expected Performance:**

- Current (8GB): ~30-60 seconds for 30-second audio
- With 16GB: ~10-20 seconds for 30-second audio
- With 24GB: ~8-15 seconds for 30-second audio

---

### Option 2: **NVIDIA GPU (Best Performance)** ⭐⭐⭐

**Setup:** Desktop PC with NVIDIA GPU (RTX 3060 or better)

**Cost:** ~$800-1500 for full desktop setup

**Impact:**

- ✅ **5-10x faster** than Mac MPS
- ✅ FP16 acceleration (2x speedup)
- ✅ Better memory management
- ✅ Can use CUDA kernels

**Recommended GPUs:**

- **RTX 3060 (12GB)** - Good value, ~$300-400
- **RTX 4060 (16GB)** - Better, ~$400-500
- **RTX 4070 (12GB)** - Excellent, ~$600-700
- **RTX 4090 (24GB)** - Best, ~$1500-2000

**Expected Performance:**

- RTX 3060: ~3-8 seconds for 30-second audio
- RTX 4070: ~2-5 seconds for 30-second audio
- RTX 4090: ~1-3 seconds for 30-second audio

**Note:** This requires a separate desktop PC. You can't add NVIDIA GPU to MacBook.

---

### Option 3: **Cloud GPU** ⭐⭐

**Services:**

- **RunPod** - ~$0.20-0.50/hour for RTX 4090
- **Vast.ai** - ~$0.15-0.40/hour
- **Lambda Labs** - ~$0.50-1.00/hour

**Cost:** Pay per use, ~$5-20/month for occasional use

**Impact:**

- ✅ Best performance (RTX 4090)
- ✅ No hardware investment
- ✅ Scalable
- ⚠️ Requires internet connection
- ⚠️ Setup complexity

---

## 📊 Performance Comparison

| Setup                | Time (30s audio) | Cost       | Recommendation            |
| -------------------- | ---------------- | ---------- | ------------------------- |
| **Current (8GB M3)** | 30-60 sec        | -          | ⚠️ Try CPU mode first     |
| **16GB M3 Mac**      | 10-20 sec        | $200-400   | ✅ **Best for Mac users** |
| **24GB M3 Mac**      | 8-15 sec         | $400-600   | ✅ Great if budget allows |
| **RTX 3060 PC**      | 3-8 sec          | $800-1200  | ✅ Best value desktop     |
| **RTX 4070 PC**      | 2-5 sec          | $1200-1500 | ✅ Excellent performance  |
| **RTX 4090 PC**      | 1-3 sec          | $2000-2500 | ✅ Best performance       |
| **Cloud GPU**        | 1-3 sec          | $5-20/mo   | ✅ No hardware needed     |

---

## 🎯 My Recommendation

### **Short Term (Free):**

1. ✅ Use CPU mode: `python webui.py --cpu`
2. ✅ Use `infer_fast()` with smaller batches
3. ✅ Close other apps
4. ✅ Process shorter texts

**Expected:** 20-40 seconds for 30-second audio (vs 30-60 currently)

### **Medium Term (Best Value):**

**Upgrade to 16GB RAM MacBook Pro**

**Why:**

- ✅ Biggest impact for Mac users
- ✅ Reasonable cost ($200-400)
- ✅ Better overall Mac experience
- ✅ Can use MPS effectively

**Expected:** 10-20 seconds for 30-second audio

### **Long Term (Best Performance):**

**Build/buy desktop PC with RTX 4070 or better**

**Why:**

- ✅ 5-10x faster than Mac
- ✅ Best for production use
- ✅ Can run multiple instances
- ✅ Better for development

**Expected:** 2-5 seconds for 30-second audio

---

## 🧪 Test Your Current Performance

Run this to see your baseline:

```bash
python quick_test_speed.py --compare
```

This will show you:

- Current generation time
- RTF (Real-Time Factor)
- Comparison with different settings

---

## 💡 Key Insights

1. **8GB RAM is the bottleneck** - not the M3 chip
2. **MPS is slower than CUDA** - but still usable with enough RAM
3. **Software optimizations help** - but hardware upgrade has bigger impact
4. **16GB is the sweet spot** - for Mac users
5. **NVIDIA GPU is best** - for ultimate performance

---

## ❓ FAQ

### Q: Can I upgrade RAM on my MacBook Pro?

**A:** No, RAM is soldered on M3 MacBook Pro. You'd need to buy a new Mac with more RAM.

### Q: Should I get 16GB or 24GB?

**A:** 16GB is sufficient for IndexTTS. 24GB is only needed if you do heavy video editing or run multiple ML models simultaneously.

### Q: Can I use external GPU with Mac?

**A:** Not easily. eGPU support was dropped on Apple Silicon. You'd need a separate PC.

### Q: Is cloud GPU worth it?

**A:** Yes, if you use it occasionally. For daily use, local hardware is better.

### Q: Will M4 Mac be faster?

**A:** Slightly, but RAM is still the main constraint. 16GB M4 would be similar to 16GB M3.

---

## ✅ Action Plan

1. **Today:** Try CPU mode and `infer_fast()` - see if it's acceptable
2. **This Week:** Test performance with `quick_test_speed.py`
3. **This Month:** Decide on hardware upgrade (16GB Mac or desktop PC)
4. **Long Term:** Consider cloud GPU for production workloads

---

**Bottom Line:** Your M3 chip is fine. **8GB RAM is the problem.** Upgrade to 16GB+ for 2-3x speedup, or get NVIDIA GPU desktop for 5-10x speedup.
