import requests
import json

prompt = "Complete the following Sentence: Once upon a time there was a"

response = requests.post("http://localhost:11434/api/generate",
                         json = {
                             "model":"llama2:latest",
                             "prompt":prompt,
                             "stream":False
                         })
# full_text = ""
# for line in response.iter_lines():
#     if line:
#         data = json.loads(line.decode("utf-8"))
#         full_text+=data.get("response", "")
full_text = response.json().get("response", "")
print("Final output:\n", full_text)