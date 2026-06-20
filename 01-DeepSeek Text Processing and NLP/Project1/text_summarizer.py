
# step1 : Create a gradio(py -3.13 -m pip install gradio)
# step2 : Run the web app(py -3.13 text_summarizer.py)

# ----------->

# . There are two main types of text summarization techniques:
# . Extractive Summarization
# · Abstractive Summarization
# DeepSeek Al uses abstractive summarization
 
# ---------->

import requests
import gradio as gr

# DeepSeek API Endpoint
OLLAMA_URL = "http://localhost:11434/api/generate"

def summarize_text(text):
    """
    Uses DeepSeek AI to summarize a given text.
    """

    payload = {
        "model": "deepseek-r1",
        "prompt": f"Summarize the following text in **3 bullet points**:\n\n{text}",
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json().get("response", "No summary generated.")
    else:
        return f"Error: {response.text}"



# Create Gradio interface
interface = gr.Interface(
    fn=summarize_text,
    inputs=gr.Textbox(lines=10, placeholder="Enter text to summarize"),
    outputs=gr.Textbox(label="Summarized Text"),
    title="AI-Powered Text Summarizer",
    description="Enter a long text and DeepSeek AI will generate a concise summary."
)

# Launch the web app
if __name__ == "__main__":
    interface.launch()


# # Test Summarization
# if __name__ == "__main__":
#     sample_text = """
#     Artificial Intelligence is transforming industries across the world. AI models like DeepSeek-R1 enable businesses to automate tasks,
#     analyze large datasets, and enhance productivity. With advancements in AI, applications range from virtual assistants to predictive analytics
#     and personalized recommendations.
#     """
#     print("### Summary ###")
#     print(summarize_text(sample_text))



#   ----------->


    # Enhancing the summarizer 

    # 1.Adjusting summary length:
    # inside payload - payload = {
    #    "prompt": f"Summarize the following text in ** one sentence **: An\n{text}",
    #    "prompt": f"Summarize the following text in ** 3 sentence **: An\n{text}",
    # }
    # 2.Multi Document summarization:
    # combined_text = doc1 + "\n\n" + doc2

    # 3.Enhancing Prompt engineering
    #  ------>**casual and technical style - pay load = {
    #    "model": "deepseek-r1",
    #    "prompt": f"Explain this text in simple words: \n\n{text}",
    #    "stream": False
    #   ------> pay load = {
    #    "model": "deepseek-r1",
    #    "prompt": f"Generate a technical summary\n\n{text}",
    #    "stream": False

