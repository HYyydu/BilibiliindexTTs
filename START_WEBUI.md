# How to Start the WebUI

## 🚀 Quick Start

### Basic Command

```bash
python webui.py
```

This will:
- Load the IndexTTS model (takes 1-2 minutes on first start)
- Start the web server on `http://localhost:7860`
- Open automatically in your browser (or go to the URL manually)

---

## 📋 Step-by-Step

### 1. Make sure you're in the project directory

```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
```

### 2. Activate virtual environment (if using one)

```bash
# If using uv/venv
source .venv/bin/activate

# Or if using conda
conda activate indextts
```

### 3. Start the WebUI

```bash
python webui.py
```

### 4. Wait for model to load

You'll see output like:
```
Loading IndexTTS model...
>> GPT weights restored from: checkpoints/gpt.pth
>> Model loaded!
Running on local URL:  http://127.0.0.1:7860
```

### 5. Open in browser

- The URL will be printed: `http://127.0.0.1:7860` or `http://localhost:7860`
- Usually opens automatically
- Or copy/paste the URL into your browser

---

## ⚙️ Common Options

### With Speed Optimizations (Recommended)

```bash
# Enable FP16 for faster inference (if GPU supports it)
python webui.py --fp16

# Enable CUDA kernels (if CUDA available)
python webui.py --cuda_kernel

# Enable both
python webui.py --fp16 --cuda_kernel
```

### Change Port

```bash
# Use a different port (e.g., 8080)
python webui.py --port 8080
```

### Force CPU Mode

```bash
# If GPU runs out of memory
python webui.py --cpu
```

### Enable Verbose Logging

```bash
# See detailed generation info
python webui.py --verbose
```

### All Options Together

```bash
python webui.py \
    --fp16 \
    --cuda_kernel \
    --port 7860 \
    --verbose
```

---

## 📊 Available Options

| Option | Description | Default |
|--------|-------------|---------|
| `--port` | Port number | 7860 |
| `--host` | Host address | 0.0.0.0 |
| `--fp16` | Enable FP16 (2x faster) | False |
| `--cuda_kernel` | Enable CUDA kernels | False |
| `--deepspeed` | Enable DeepSpeed | False |
| `--cpu` | Force CPU mode | Auto-detect |
| `--verbose` | Verbose logging | False |
| `--model_dir` | Model directory | ./checkpoints |

---

## ✅ Verification Checklist

Before starting, make sure:

- [ ] Model checkpoints exist in `checkpoints/` directory
  - `config.yaml`
  - `gpt.pth`
  - `s2mel.pth` (for IndexTTS2)
  - `bpe.model`
  - Other required files

- [ ] Dependencies installed
  ```bash
  pip install gradio torch torchaudio
  ```

- [ ] GPU available (optional, but recommended)
  ```python
  python -c "import torch; print('CUDA:', torch.cuda.is_available())"
  ```

---

## 🌐 Accessing from Other Devices

If you want to access from other devices on your network:

```bash
# Start with host 0.0.0.0 (default)
python webui.py --host 0.0.0.0 --port 7860

# Then access from other device:
# http://YOUR_COMPUTER_IP:7860
# e.g., http://192.168.1.100:7860
```

To find your IP:
- Mac/Linux: `ifconfig | grep "inet "`
- Windows: `ipconfig`

---

## 🐛 Troubleshooting

### Port Already in Use

```bash
# Error: Address already in use
# Solution: Use a different port
python webui.py --port 8080
```

### Model Not Loading

```bash
# Check if checkpoints exist
ls checkpoints/

# Should see:
# - config.yaml
# - gpt.pth
# - bpe.model
# etc.
```

### Out of Memory

```bash
# Use CPU mode or reduce batch size
python webui.py --cpu
```

### Slow Loading

- First load takes 1-2 minutes (model initialization)
- Subsequent loads are faster
- Use `--fp16` to reduce memory usage

### Browser Not Opening

- Manually go to: `http://localhost:7860`
- Check firewall settings
- Try `http://127.0.0.1:7860`

---

## 💡 Quick Tips

1. **First Time:** 
   - Model loading takes 1-2 minutes
   - Be patient!

2. **GPU Users:**
   - Use `--fp16` for 2x faster inference
   - Use `--cuda_kernel` for additional speedup

3. **CPU Users:**
   - It will work but be slower
   - Consider using `--cpu` flag explicitly

4. **Development:**
   - Use `--verbose` to see generation details
   - Check console for timing information

---

## 📱 Using the WebUI

Once started:

1. **Upload Voice Sample**
   - Click "Upload" in "音色参考音频" (Voice Reference Audio)
   - Select a WAV file (3-5 seconds recommended)

2. **Enter Text**
   - Type or paste text in "文本" (Text) field
   - Supports Chinese and English

3. **Configure Settings** (Optional)
   - Adjust emotion settings
   - Change `num_beams` (default is now 1 for speed)
   - Modify other generation parameters

4. **Generate**
   - Click the generate button
   - Wait for audio to generate
   - Download or play the result

---

## 🎯 Example Session

```bash
# Terminal 1: Start WebUI
$ cd /Users/yuyan/BilibiliIndexTTS/index-tts
$ python webui.py --fp16

# Output:
Loading IndexTTS model...
>> GPT weights restored from: checkpoints/gpt.pth
...
Running on local URL:  http://127.0.0.1:7860

# Browser opens automatically, or go to:
# http://localhost:7860
```

**That's it!** The WebUI should now be running. 🚀

