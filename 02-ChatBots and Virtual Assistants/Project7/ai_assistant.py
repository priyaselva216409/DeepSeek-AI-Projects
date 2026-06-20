import requests
import gradio as gr
import speech_recognition as sr
import pyttsx3

# DeepSeek API URL
OLLAMA_URL = "http://localhost:11434/api/generate"

def ai_assistant(text, language):
    """
    Uses DeepSeek AI to respond to queries in a selected language.
    """
    # Initialize engine inside the function for stability
    engine = pyttsx3.init()
    
    # Create the prompt using the arguments passed from Gradio
    prompt = f"Respond in {language}. Act as a personal AI assistant for this query: {text}"

    # Ensure this dictionary is formatted correctly
    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        
        if response.status_code == 200:
            ai_response = response.json().get("response", "No response received.")
            
            # Speak the response
            engine.say(ai_response)
            engine.runAndWait()
            
            return ai_response
        else:
            return f"Server Error: {response.status_code}"
            
    except Exception as e:
        return f"Connection Error: Ensure Ollama is running. ({str(e)})"

# Voice Command Function
def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        return recognizer.recognize_google(audio)
    except:
        return "Could not understand audio."

# Gradio Interface
# We define TWO inputs to match the TWO arguments in ai_assistant(text, language)
interface = gr.Interface(
    fn=ai_assistant,
    inputs=[
        gr.Textbox(lines=3, label="Type your question here"),
        gr.Dropdown(
            choices=["English", "Tamil", "Hindi", "French", "Spanish"], 
            value="English", 
            label="Select Language"
        )
    ],
    outputs="text",
    title="AI Personal Assistant",
    description="Ask a question and choose the language for the AI response."
)

if __name__ == "__main__":
    interface.launch()


# Enhancing the Al Assistant

# · Expanding Functionality
# . Voice Control with Wake Words
# · Multi-Language Support
# . Deploying the Al Assistant as an API


# -------->
# Why Use an Al Legal Assistant?

# . Saves Time
# . Improves Accuracy
# · Reduces Costs
# . Enhances Compliance
# · Customizable Output

# Common Use Cases
# · Drafting employment agreements.
# · Creating business partnership contracts.
# · Generating rental agreements.
# . Writing privacy policies & terms of service.
# . Reviewing and summarizing contracts.


# ---------->

# How an Al Legal Assistant Works

# · Receive user input (e.g., contract type, parties involved, contract duration)
# · Generate a customized legal document based on predefined templates
# . Ensure legal compliance using Al-generated clauses
# . Return the drafted contract to the user.

# · Example:
# . Al-Generated Rental Agreement
# . User Input: Generate a rental agreement for a one-year lease between John Doe (tenant) and Jane Smith(landlord).
# . Al Response: RENTAL AGREEMENT This Rental Agreement is made and entered into on [DATE], between
# Jane Smith ("Landlord") and John Doe ("Tenant"). The Tenant agrees to lease the property located at
# [Address] for a period of 12 months ...

# -------->
# Enhancing the Al Legal Assistant

# . Expanding Document Types
# · Multi-Language Support
# . Deploy as an API