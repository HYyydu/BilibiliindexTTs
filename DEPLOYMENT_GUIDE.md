# IndexTTS2 Deployment Guide

## ✅ Installation Complete!

Your IndexTTS2 system has been successfully deployed on your computer.

### What Was Installed:

1. ✅ **uv package manager** - Project dependency manager
2. ✅ **Python 3.10.19** - Automatically installed by uv
3. ✅ **All project dependencies** - 164 packages including PyTorch, Gradio, Transformers, etc.
4. ✅ **Model files** - IndexTTS-2 models downloaded from HuggingFace
5. ✅ **GPU acceleration** - Apple MPS (Metal Performance Shaders) detected

### Installation Summary:

- **Virtual Environment**: `.venv` directory (automatically managed by uv)
- **Python Version**: 3.10.19
- **Model Location**: `checkpoints/` directory
- **GPU Backend**: Apple MPS (for Apple Silicon Macs)

## 🚀 How to Use

### Option 1: Web UI (Recommended for beginners)

Start the web interface:

```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
uv run webui.py
```

> **Note**: If you get "command not found: uv", make sure `~/.local/bin` is in your PATH. It should already be added to your `.zshrc` file. If not, run:
> ```bash
> export PATH="$HOME/.local/bin:$PATH"
> ```
> Or open a new terminal window.

Then open your browser and visit: `http://127.0.0.1:7860`

**Advanced options for WebUI:**
```bash
# Use FP16 (faster, lower memory usage)
uv run webui.py --fp16

# Use DeepSpeed acceleration (if installed)
uv run webui.py --deepspeed

# Use CUDA kernel compilation (if available)
uv run webui.py --cuda_kernel

# See all options
uv run webui.py -h
```

### Option 2: Python Script

Use IndexTTS2 in your own Python code:

```python
from indextts.infer_v2 import IndexTTS2

# Initialize the model
tts = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=False,  # Set to True for faster inference
    use_cuda_kernel=False,
    use_deepspeed=False
)

# Basic voice cloning
text = "Hello, this is a test of IndexTTS2!"
tts.infer(
    spk_audio_prompt='examples/voice_01.wav',
    text=text,
    output_path="output.wav",
    verbose=True
)

# With emotion control
text = "酒楼丧尽天良，开始借机竞拍房间，哎，一群蠢货。"
tts.infer(
    spk_audio_prompt='examples/voice_07.wav',
    text=text,
    output_path="output.wav",
    emo_audio_prompt="examples/emo_sad.wav",
    emo_alpha=0.9,
    verbose=True
)
```

### Option 3: Command Line

Run Python scripts using uv:

```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
PYTHONPATH="$PYTHONPATH:." uv run indextts/infer_v2.py
```

## 📝 Important Notes

1. **Always use `uv run`** to run scripts - this ensures the correct virtual environment is used (managed automatically by uv).

2. **Model files location**: The models are in the `checkpoints/` directory:
   - `bpe.model` - Tokenizer model
   - `gpt.pth` - GPT model weights (3.5GB)
   - `s2mel.pth` - Speech-to-mel model (1.2GB)
   - `config.yaml` - Configuration file
   - `wav2vec2bert_stats.pt` - Statistics file

3. **Example audio files**: Sample voice prompts are in the `examples/` directory.

4. **Output location**: Generated audio files will be saved to `outputs/` directory when using the WebUI.

5. **GPU Acceleration**: Your Mac uses Apple MPS (Metal Performance Shaders) for GPU acceleration. This is automatically used by PyTorch.

## 🔧 Troubleshooting

### If you need to reinstall dependencies:
```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
uv sync --all-extras
```

### If you need to update models:
```bash
cd /Users/yuyan/BilibiliIndexTTS/index-tts
export PATH="/Users/yuyan/.local/bin:$PATH"
hf download IndexTeam/IndexTTS-2 --local-dir=checkpoints
```

### If HuggingFace is slow:
```bash
export HF_ENDPOINT="https://hf-mirror.com"
```

### Check GPU availability:
```bash
uv run tools/gpu_check.py
```

## 📚 Additional Resources

- **Documentation**: See `README.md` for detailed usage instructions
- **Examples**: Check `examples/cases.jsonl` for example configurations
- **GitHub**: https://github.com/index-tts/index-tts
- **Model Card**: https://huggingface.co/IndexTeam/IndexTTS-2

## 🎉 You're Ready!

Your IndexTTS2 installation is complete and ready to use. Start with the Web UI for the easiest experience, or dive into the Python API for more control.

Happy voice synthesis! 🎤

