import requests
import gradio as gr

# DeepSeek API URL (Ensure Ollama is running locally)
OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_symptoms(symptoms):
    """
    Uses DeepSeek AI to analyze symptoms and provide possible conditions.
    """
    if not symptoms.strip():
        return "Please enter your symptoms."

    prompt = (
        f"Analyze the following symptoms and suggest possible health conditions:\n\n"
        f"Symptoms: {symptoms}\n\n"
        "Provide a short list of possible causes and general advice (no treatment recommendations)."
    )

    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_URL, json=payload)
        
        if response.status_code == 200:
            return response.json().get("response", "No information available.")
        else:
            return f"Error {response.status_code}: {response.text}"
            
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama. Make sure the Ollama server is running on localhost:11434."

# Create Gradio interface
interface = gr.Interface(
    fn=analyze_symptoms,
    inputs=gr.Textbox(lines=2, placeholder="Enter your symptoms (e.g., fever, cough, sore throat)"),
    outputs=gr.Textbox(label="Possible Conditions and Advice"),
    title="AI Medical Symptom Checker",
    description="Enter your symptoms, and the AI will suggest possible causes and general advice.",
)

# Launch the web app
if __name__ == "__main__":
    interface.launch()

# # Test Medical Symptom Checker
# if __name__ == "__main__":
#     test_symptoms = "Fever, cough, body aches"
#     print("### AI Medical Analysis ###")
#     print(analyze_symptoms(test_symptoms))



# ------>
# Why Use an Al Medical Symptom Checker?

# . Provides Instant Health Insights
# . Reduces Anxiety
# · Saves Time
# . Improves Health Awareness

# Common Use Cases
# . Checking symptoms before visiting a doctor.
# . Analyzing fitness-related health concerns.
# . Assessing common child illnesses.
# . Identifying dental or skin conditions.
# . Providing guidance on minor ailments.

# -------->
# How the Medical Symptom Checker Works

# · Receive user input (list of symptoms)
# . Analyze symptoms and identify possible conditions
# · Provide general advice (e.g., see a doctor, drink fluids, rest)
# . Offer relevant health recommendations (but NOT treatment)
# . Example: Symptom Analysis
# . User Input: I have a sore throat, fever, and fatigue.
# . Al Response:
# . Possible conditions: Common cold, flu, or strep throat.
# . Advice: Rest, drink warm fluids, and consult a doctor if symptoms persist.