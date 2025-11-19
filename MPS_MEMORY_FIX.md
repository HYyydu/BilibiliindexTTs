# Fix: MPS Backend Out of Memory Error

## ❌ The Error

```
RuntimeError: MPS backend out of memory
MPS allocated: 9.05 GiB, max allowed: 9.07 GiB
Tried to allocate 34.24 MiB on private pool
```

**What it means:** Your Apple Silicon Mac (M1/M2/M3) GPU memory is exhausted. The model is trying to use GPU acceleration but there's not enough memory.

---

## ✅ Solutions (Try in Order)

### Solution 1: Force CPU Mode (Easiest) ⭐

**Use CPU instead of GPU** - slower but works reliably:

```bash
# Start WebUI with CPU mode
python webui.py --cpu
```

Or in code:

```python
from indextts.infer_v2 import IndexTTS2

tts = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    device="cpu",  # Force CPU mode
    use_fp16=False,  # Disable FP16 on CPU
)
```

**Pros:** ✅ Works immediately, stable  
**Cons:** ⚠️ Slower (but still reasonable with optimizations)

---

### Solution 2: Clear MPS Cache (Quick Fix)

**Clear GPU memory cache** before running:

```bash
# Start Python and clear cache
source .venv/bin/activate
python -c "import torch; torch.mps.empty_cache(); print('✅ Cache cleared')"

# Then start WebUI
python webui.py
```

Or add to your code:

```python
import torch
torch.mps.empty_cache()  # Clear MPS cache
```

---

### Solution 3: Disable FP16 on MPS

**MPS doesn't always benefit from FP16**, disable it:

```bash
# Don't use --fp16 flag
python webui.py
# (not: python webui.py --fp16)
```

Or in code:

```python
tts = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=False,  # Disable FP16 on MPS
)
```

**Note:** The code should already disable FP16 on MPS automatically (see `infer_v2.py:68`), but double-check.

---

### Solution 4: Process in Smaller Chunks

**Reduce batch sizes and segment lengths**:

```python
# In webui.py or your code
tts.infer_generator(
    ...,
    max_text_tokens_per_segment=60,  # Reduce from 120 (smaller chunks)
    # Process shorter segments at a time
)
```

Or use `infer_fast()` with smaller bucket size:

```python
tts.infer_fast(
    ...,
    max_text_tokens_per_segment=60,
    segments_bucket_max_size=2,  # Reduce from 4 (smaller batches)
)
```

---

### Solution 5: Increase MPS Memory Limit (Advanced) ⚠️

**WARNING:** May cause system instability. Only try if others don't work:

```bash
# Set environment variable to disable upper limit
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.0

# Then start WebUI
python webui.py
```

**Risks:**

- ⚠️ May cause system to become unresponsive
- ⚠️ May require force restart
- ⚠️ Not recommended for production

**Better approach:**

```bash
# Use a smaller ratio instead of 0.0
export PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.7
python webui.py
```

---

### Solution 6: Close Other Apps

**Free up system memory**:

- Close other GPU-intensive apps (video editors, games, etc.)
- Close browser tabs with heavy content
- Restart your Mac if needed

---

## 🎯 Recommended Approach for Mac Users

### For Development/Testing:

```bash
# Use CPU mode - stable and reliable
python webui.py --cpu
```

### For Production/When You Need Speed:

1. Close other apps
2. Clear MPS cache
3. Use smaller batch sizes
4. Process in smaller chunks

---

## 📊 Memory Usage Comparison

| Mode                    | Memory Usage | Speed    | Stability  |
| ----------------------- | ------------ | -------- | ---------- |
| **MPS (GPU)**           | ~9GB         | Fast     | ⚠️ May OOM |
| **CPU**                 | ~8GB RAM     | Slower   | ✅ Stable  |
| **MPS + FP16**          | ~5GB         | Fast     | ⚠️ May OOM |
| **CPU + Optimizations** | ~8GB RAM     | Moderate | ✅ Stable  |

---

## 🔍 Check Your Memory

### Check Available Memory:

```python
import torch

if torch.backends.mps.is_available():
    print(f"MPS Available: Yes")
    print(f"MPS Built: {torch.backends.mps.is_built()}")
    # Note: PyTorch doesn't expose MPS memory directly
    # but you can check system memory
else:
    print("MPS Not Available")
```

### Monitor Memory During Use:

- Open Activity Monitor
- Watch "Memory Pressure"
- If it's red/yellow, you're running low

---

## 💡 Best Practices for Mac Users

1. **Always use `--cpu` flag** on Mac for stability:

   ```bash
   python webui.py --cpu
   ```

2. **Keep other apps closed** when running IndexTTS

3. **Process shorter texts** to reduce memory usage

4. **Use infer_fast()** with smaller batch sizes:

   ```python
   tts.infer_fast(
       ...,
       segments_bucket_max_size=2,  # Small batches
       max_text_tokens_per_segment=60,  # Short segments
   )
   ```

5. **Clear cache between runs**:
   ```python
   import torch
   torch.mps.empty_cache()
   ```

---

## 🐛 Troubleshooting Steps

### Step 1: Try CPU Mode First

```bash
python webui.py --cpu
```

If this works, the issue is GPU memory, not code.

### Step 2: Check WebUI Configuration

Make sure WebUI isn't forcing MPS:

```bash
# Check if webui.py has --cpu flag available
python webui.py --help
```

### Step 3: Modify WebUI to Default to CPU on Mac

You can edit `webui.py` to default to CPU on Mac:

```python
# In webui.py, around line 58
import platform

# Auto-detect Mac and use CPU
if platform.system() == "Darwin":  # macOS
    device = "cpu" if cmd_args.cpu else "cpu"  # Always CPU on Mac
```

---

## 📝 Quick Reference

**Immediate Fix:**

```bash
source .venv/bin/activate
python webui.py --cpu
```

**For API Server:**

```python
tts = IndexTTS2(
    ...,
    device="cpu",  # Force CPU
    use_fp16=False,
)
```

**Clear Cache:**

```python
import torch
torch.mps.empty_cache()
```

---

## ✅ Summary

**The error:** MPS (Apple GPU) ran out of memory (9.05/9.07 GiB used).

**Best fix:** Use CPU mode on Mac:

```bash
python webui.py --cpu
```

**Why it happens:**

- Apple Silicon GPUs have limited shared memory (~9GB)
- IndexTTS models are large
- MPS doesn't manage memory as efficiently as CUDA

**Solution:** CPU mode is slower but stable on Mac. The Phase 1 optimizations (num_beams=1) still work on CPU and provide good speedup!

---

**Try this now:**

```bash
source .venv/bin/activate
python webui.py --cpu
```

This should work! 🚀
