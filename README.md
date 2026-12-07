# Local Coding Assistant

A Gradio app that sends coding prompts to **Qwen2.5-Coder 1.5B** through Ollama on your computer. The prompt and generated code appear side by side. Once the model and Python packages are installed, generation works offline.

- Ollama model tag: `qwen2.5-coder:1.5b`
- Model download: about 986 MB ([Ollama model page](https://ollama.com/library/qwen2.5-coder:1.5b))

## Run on Windows

1. Install [Python 3.12](https://www.python.org/downloads/windows/) and [Ollama for Windows](https://ollama.com/download/windows). Open Ollama from the Start menu and leave it running.
2. Open PowerShell in the project folder. Download the model and run the app.

   ```powershell
   ollama pull qwen2.5-coder:1.5b
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   .\.venv\Scripts\python.exe app\main.py
   ```

3. Open [http://127.0.0.1:7860](http://127.0.0.1:7860) in your browser, or use the local URL printed in PowerShell. Click **Use example**, then **Generate code**. The first response can take longer while Ollama loads the model.

If you store models on a roomier drive, set the Windows user variable `OLLAMA_MODELS` to that folder and restart Ollama before pulling the model. [Ollama Windows instructions](https://docs.ollama.com/windows#changing-model-location)

## Example prompt

> Write a Python function named is_palindrome that ignores spaces and capitalization. Include two short usage examples.

The result should include a function that returns `True` for `"Never odd or even"` and `False` for `"hello"`. For the lab screenshot, keep the prompt and generated function visible together.
