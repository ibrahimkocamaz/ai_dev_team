# 🚀 Ollama Setup Guide

## Quick Install

### Windows
1. Download installer from [ollama.com/download](https://ollama.com/download)
2. Run the installer
3. Ollama will start automatically

### Linux/Mac
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

## Pull Required Model

```bash
ollama pull deepseek-coder:33b
```

Downloading may take 10-15 minutes (~19GB file).

## Verify Installation

```bash
ollama list
```

Should show `deepseek-coder:33b` in the list.

## Start Ollama Server

Ollama usually runs automatically. If not:

```bash
ollama serve
```

## Test the Model

```bash
ollama run deepseek-coder:33b "Write a Python hello world function"
```

## Install Python Dependencies

```bash
cd c:\Users\Laura Kocamaz\Desktop\ai_code_agent
pip install -r requirements.txt
```

## Run Test

```bash
python main.py test
```

Expected output:
```json
{
  "status": "ai_dev_team_initialized",
  "agents": ["Team Leader", "Developer", "Reviewer", "Tester"],
  "workflow_ready": true,
  "retry_limit": 3
}
```

## Troubleshooting

### "Connection refused" error
- Make sure Ollama is running: `ollama serve`
- Check it's running: `curl http://localhost:11434`

### "Model not found" error
- Pull the model: `ollama pull codellama:13b`
- Verify: `ollama list`

### Out of memory errors
- Try a smaller model: `ollama pull codellama:7b`
- Update `ai/graph.py` to use `codellama:7b`

## Model Comparison

| Model | Size | RAM Needed | Speed | Code Quality |
|-------|------|------------|-------|--------------|
| **deepseek-coder:33b** ⭐ | 19GB | 24GB+ | Medium | **Outstanding** |
| codellama:13b | 8GB | 12GB+ | Fast | Excellent |
| codellama:7b | 4GB | 6GB+ | Very Fast | Good |
| llama3.1:8b | 5GB | 8GB+ | Very Fast | Very Good |

## Changing Models

Edit `ai/graph.py` and replace all instances of:
```python
llm = ChatOllama(model="deepseek-coder:33b", temperature=0)
```

With your preferred model (if needed):
```python
llm = ChatOllama(model="codellama:13b", temperature=0)
```

## ✅ System Now Uses:
- ✅ **Ollama** (local LLM)
- ✅ **No API key needed**
- ✅ **100% free**
- ✅ **Runs offline**
- ✅ **Private & secure**
