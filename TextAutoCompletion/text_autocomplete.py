import json
import requests
import gradio as gr



def autocomplete(input_text):

    model = "qwen:latest"
    prompt = "Complete the following sentence about artificial intelligence :{input_text}"

    with requests.post("http://localhost:11434/api/generate",
                                json = {
                                "model":model,
                                "prompt" : prompt,
                                "stream":True,
                                "options":{
                                    "temperature":0.3,
                                    "num_predict":60
                                }
            
                                },
                                stream=True

    )as response:
        text = ""
        for line in response.iter_lines():
            if line:
                data = line.decode("utf-8")
                if data.startswith("data: "):
                    data = data[6:]
                try:
                    token = json.loads(data).get("response","")
                    text+=token
                    yield text
                except:
                    continue

gr.Interface(
    fn=autocomplete,
    inputs = gr.Textbox(label="enter your text", placeholder= "Start your sentence here..."),
    outputs = gr.Textbox(label="Model completion"),
    title="AI text AutoCompletion Bot",
    description=" Powered by your local ollama model(Qwen)"
).launch()
