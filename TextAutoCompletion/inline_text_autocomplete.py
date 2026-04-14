import requests
import gradio as gr

def autocomplete_suggestion(user_input):
    if not user_input.strip():
        return ""

    prompt = f"Complete this sentence naturally but briefly (max 10 words): {user_input}"

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen:latest",
                "prompt": prompt,
                "stream": False
            },
            timeout=30
        )
        data = response.json()
        result = data.get("response", "").strip()
        return f"<span id='ghost-text' style='color:gray;'>{result}</span>"
    except Exception as e:
        return f"<span style='color:red;'> Error: {str(e)}</span>"

with gr.Blocks() as demo:
    gr.Markdown("## Text Autocompletion (Copilot-style using Ollama)")
    text = gr.Textbox(label="Start typing below", lines=2, placeholder="Type something...")
    suggestion = gr.HTML(label="Suggestion")

    text.change(autocomplete_suggestion, inputs=text, outputs=suggestion)

    #  must be inside this block
    demo.load(
        None,
        None,
        None,
        js="""
        () => {
            const textbox = document.querySelector('textarea');
            const ghost = document.getElementById('ghost-text');

            textbox.addEventListener('input', () => {
                if (ghost) {
                    ghost.style.position = 'absolute';
                    ghost.style.pointerEvents = 'none';
                    ghost.style.opacity = '0.5';
                    ghost.style.color = 'gray';
                    ghost.style.top = textbox.offsetTop + 'px';
                    ghost.style.left = textbox.offsetLeft + 'px';
                    ghost.style.padding = '10px';
                    ghost.style.width = textbox.offsetWidth + 'px';
                    ghost.style.height = textbox.offsetHeight + 'px';
                    ghost.style.fontFamily = 'inherit';
                    ghost.style.fontSize = 'inherit';
                }
            });

            // Handle Tab key acceptance
            textbox.addEventListener('keydown', (e) => {
                if (e.key === 'Tab' && ghost && ghost.innerText.trim()) {
                    e.preventDefault();
                    textbox.value += ghost.innerText;
                    ghost.innerText = '';
                }
            });
        }
        """
    )

demo.launch()
