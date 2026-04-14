
import requests
import os
from dotenv import load_dotenv 

load_dotenv()

#define the llm model name which we will be using 
model = "llama2:latest"

question = input("Ask your question on python language to your python study buddy")
prompt = f"""
    You are an expert on the python language.
    Whenever certain questions are asked , yo need to provide response in below format 

    -Concept
    -Example code showing the concept implementation 
    - Explanation of example and how the concept is done for the user to understand better 

    Provide answer for the question :{question}
"""

messages = [{
    "role":"user",
    "content":prompt
}]

completion = requests.post("http://localhost:11434/api/generate",
                            json = {
                               "model":model,
                               "prompt" : prompt,
                               "stream":False
                            }

                           )
print(completion.json().get("response", ""))