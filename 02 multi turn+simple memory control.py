from google import genai
from dotenv import load_dotenv
import os
import json
load_dotenv()
client = genai.Client()
m =[]
memory_file = "memory.json"

if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        try:
            m = json.load(f)
        except json.JSONDecodeError:
            m = []
else:
    m = []
def inq(promt):
    m.append({"role":"user","parts":[{"text": promt}]})

    response = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=m
    )
    reply = response.text
    print(reply)
    m.append({"role":"model","parts":[{"text":reply}]})
    with open(memory_file,"w") as f:
        json.dump(m,f,indent=2)
inq(input("Enter your promt: "))