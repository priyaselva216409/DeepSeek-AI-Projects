
# for deploy using fastAPI 
# Step 1 : Install fastApi(pip install fastapi uvicorn)
# Step 2 : Create an app file for that API
# Step 3 : Run the API


from fastapi import FastAPI
from pydantic import BaseModel  # <--- Add this
import requests

app = FastAPI()
OLLAMA_URL = "http://localhost:11434/api/generate"

# Step 1: Define the data structure
class SummaryRequest(BaseModel):
    text: str

@app.post("/summarize/")
def summarize_text(item: SummaryRequest): # <--- Use the model here
    # Access the text using item.text
    payload = {
        "model": "deepseek-r1", 
        "prompt": f"Summarize:\n\n{item.text}", 
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload)
        return response.json().get("response", "No summary generated.")
    except Exception as e:
        return {"error": f"Ollama Connection Error: {str(e)}"}

# Run with: uvicorn app:app --reload

# ----> use this is for py 3.13 because others one version does not support so crashed.
# py -3.13 -m pip install fastapi uvicorn requests
# py -3.13 -m uvicorn app:app --reload