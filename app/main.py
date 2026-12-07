import gradio as gr
import requests

MODEL = "qwen2.5-coder:1.5b"
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"
EXAMPLE_PROMPT = (
    "Write a Python function named is_palindrome that ignores spaces and "
    "capitalization. Include two short usage examples."
)


def generate_code(prompt: str) -> str:
    if not prompt or not prompt.strip():
        return "Enter a coding prompt or click **Use example**."

    # A system message keeps the response focused on code.
    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a concise coding assistant. When asked to write "
                    "a function, provide a complete function in a fenced Markdown "
                    "code block. Include examples if asked."
                ),
            },
            {"role": "user", "content": prompt.strip()},
        ],
        "stream": False,
        "options": {"temperature": 0.2},
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=(5, 180))
        if response.status_code == 404:
            return f"Model missing. Run `ollama pull {MODEL}` and try again."
        response.raise_for_status()
    except requests.Timeout:
        return "Ollama took too long to respond. Try a shorter prompt."
    except requests.ConnectionError:
        return "Could not reach Ollama. Open Ollama and try again."
    except requests.RequestException:
        return "Ollama could not generate a response. Check the Ollama app and try again."

    try:
        answer = response.json()["message"]["content"]
    except (ValueError, KeyError, TypeError):
        return "Ollama returned an unexpected response. Try again."

    if isinstance(answer, str) and answer.strip():
        return answer.strip()
    return "The model returned an empty response. Try rephrasing your prompt."


with gr.Blocks(title="Local Coding Assistant", analytics_enabled=False) as app:
    gr.Markdown(f"# Local Coding Assistant\n\nOllama model · `{MODEL}`")
    with gr.Row():
        with gr.Column(min_width=300):
            prompt_box = gr.Textbox(
                label="Coding prompt",
                placeholder="Describe the function you want to generate.",
                lines=6,
            )
            with gr.Row():
                example = gr.Button("Use example")
                generate = gr.Button("Generate code", variant="primary")
        with gr.Column(min_width=300, variant="panel"):
            gr.Markdown("### Model response")
            result = gr.Markdown("Generated code will appear here.", buttons=["copy"])

    example.click(lambda: EXAMPLE_PROMPT, outputs=prompt_box, queue=False)
    generate.click(generate_code, inputs=prompt_box, outputs=result)


if __name__ == "__main__":
    theme = gr.themes.Soft(
        primary_hue="teal",
        neutral_hue="slate",
        font=["system-ui", "sans-serif"],
        font_mono=["Consolas", "monospace"],
    )
    app.launch(server_name="127.0.0.1", share=False, theme=theme)
