# Local Coding Assistant

A Gradio app that sends coding prompts to **Qwen2.5-Coder 1.5B** through Ollama on your computer. The prompt and generated code appear side by side. Once the model and Python packages are installed, generation works offline.

- Ollama model tag: `qwen2.5-coder:1.5b`
- Model download: about 986 MB ([Ollama model page](https://ollama.com/library/qwen2.5-coder:1.5b))

## Run in VS Code on Windows

1. Install [Python 3.12](https://www.python.org/downloads/windows/), [Ollama for Windows](https://ollama.com/download/windows), and the [Python extension for VS Code](https://marketplace.visualstudio.com/items?itemName=ms-python.python). Open Ollama from the Start menu and leave it running.
2. Clone this repository and open its folder in VS Code. In VS Code, select **Terminal → New Terminal** and run these PowerShell commands once.

   ```powershell
   ollama pull qwen2.5-coder:1.5b
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

3. In **Run and Debug**, select **Run Local Coding Assistant** and press **F5**. To start it from the terminal, run `.\.venv\Scripts\python.exe app\main.py`.
4. Open [http://127.0.0.1:7860](http://127.0.0.1:7860) in your browser, or use the local URL printed in the terminal. Click **Use example**, then **Generate code**. The first response can take longer while Ollama loads the model.

If you store models on a roomier drive, set the Windows user variable `OLLAMA_MODELS` to that folder and restart Ollama before pulling the model. [Ollama Windows instructions](https://docs.ollama.com/windows#changing-model-location)

## Example prompt

> Write a Python function named is_palindrome that ignores spaces and capitalization. Include two short usage examples.

The result should include a function that returns `True` for `"Never odd or even"` and `False` for `"hello"`. For the lab screenshot, keep the prompt and generated function visible together.
