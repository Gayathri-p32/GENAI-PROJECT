from dotenv import load_dotenv
import os

load_dotenv()

#Acces the GITHUB_TOKEN variable 
github_token = os.getenv("GITHUB_TOKEN")
print(github_token)