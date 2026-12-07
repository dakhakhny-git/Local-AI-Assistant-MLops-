# Local Coding Assistant

Type a coding question and the app shows you code. It uses Gradio and runs `qwen2.5-coder:1.5b` on your computer with Ollama. After setup, it works without internet.

## Set up on Windows

1. Install [Python 3.12](https://www.python.org/downloads/windows/) and [Ollama for Windows](https://ollama.com/download/windows).
2. Open Ollama from the Start menu and leave it running.
3. Download or clone this repo. Open PowerShell in the project folder and run these commands once.

   ```powershell
   ollama pull qwen2.5-coder:1.5b
   py -3.12 -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

## Start the app

Run this in PowerShell from the project folder.

```powershell
.\.venv\Scripts\python.exe app\main.py
```

If you use VS Code, install the Python and Python Debugger extensions. Open **Run and Debug**, pick **Run Local Coding Assistant**, and press **F5**.

Open [the app in your browser](http://127.0.0.1:7860). Try typing **Create a simple calculator in Python**, then click **Generate code**. The first answer may take a little longer.
