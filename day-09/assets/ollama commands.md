# Ollama Setup Commands

## Installation

For this course, download the model once with `ollama pull qwen3:4b`. `pull` saves the model locally; `run` starts a chat with it.
Download the latest version of Ollama from the [official website](https://ollama.com)


### Ollama CLI Cheat Sheet

Quick reference for basic `ollama` commands.

## Commands Overview

- **serve**: Start the Ollama service.
- **create**: Create a new model using a Modelfile.
- **show**: Display details for a specific model.
- **run**: Execute a model.
- **stop**: Stop a running model.
- **pull**: Download a model from a registry.
- **push**: Upload a model to a registry.
- **list**: List all available models.
- **ps**: Show currently running models.
- **cp**: Copy a model to a new location.
- **rm**: Delete a model.
- **help**: Display help for commands.

## Flags

- **-h, --help**: Show help information.
- **-v, --version**: Show version details. 

Use `ollama [command]` to execute any command above.

## Ollama Command Cheat Sheet

A quick reference for commands inside Ollama models:

- **/set**: Set session variables.
- **/show**: Display information about the current model.
- **/load <model>**: Load a specific session or model.
- **/save <model>**: Save your current session.
- **/clear**: Clear the session context.
- **/bye**: Exit the session.
- **/?, /help**: Show help for commands.
- **/? shortcuts**: Display help for keyboard shortcuts.

**Tip:** Use `"""` to start a multi-line message.

## Ollama API Cheat Sheet [Link](https://github.com/ollama/ollama/blob/main/docs/api.md)
### Generate
```bash
POST /api/generate
curl http://localhost:11434/api/generate -d '{
  "model": "qwen3:4b",
  "prompt": "Why is the sky blue?",
  "stream": false
}'
```

### Chat Completion
```bash
POST /api/chat
curl http://localhost:11434/api/chat -d '{
  "model": "qwen3:4b",
  "messages": [
    {
      "role": "user",
      "content": "why is the sky blue?"
    }
  ],
  "stream": false
}'
```

## Create a New Model with Custom Settings [Link](https://github.com/ollama/ollama/blob/main/docs/modelfile.md)
    
```bash
ollama create kgp-tutor -f .\modelfile.txt
ollama run kgp-tutor
```

## Course model 
Use `qwen3:4b` for the course. Run `ollama pull qwen3:4b` before class.