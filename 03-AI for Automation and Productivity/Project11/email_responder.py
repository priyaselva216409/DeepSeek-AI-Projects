import requests
import gradio as gr

# DeepSeek API URL
OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_email_response(email_content, tone="Formal"):
    """
    Uses DeepSeek AI to generate an appropriate email response.
    """
    prompt = f"Generate an {tone} email as a response from the cutomer support team to the customer for the following email:\n\n{email_content}\n\n" \
             "Ensure the response is polite, clear, and professional."

    # prompt = f"Write an email response in {language}:\n\n{email_content}"

    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json().get("response", "No response generated.")
    else:
        return f"Error: {response.text}"

# Create Gradio interface
interface = gr.Interface(
    fn=generate_email_response,
    inputs=[
        gr.Textbox(lines=5, placeholder="Paste the email content here"),
        gr.Radio(["Formal", "Casual", "Friendly"], label="Tone"),
    ],
    outputs=gr.Textbox(label="AI-Generated Email Response"),
    title="AI-Powered Email Responder",
    description="Paste an email and let AI generate a professional response."
)

# Launch the web app
if __name__ == "__main__":
    interface.launch()

# # Test AI Email Responder
# if __name__ == "__main__":
#     test_email = "

#     print("### AI-Generated Email Response ###")
#     print(generate_email_response(test_email))

# ------------>
# Why Use an Al Email Responder?

# . Saves Time
# · Enhances Professionalism
# · Customizable
# · Consistent Replies
# . Improves Productivity

# Common Use Cases

# . Customer Support Emails
# . Business Communication
# . Job Application Responses
# . Meeting & Scheduling Emails


# -------->

# How the Al Email Responder Works

# . Receive an incoming email or user prompt
# . Analyze the intent and generate an appropriate response
# · Provide customization options (e.g., tone: formal/informal)
# . Return an Al-generated reply for review or direct sending
# . Example: Automated Email Response
# . Incoming Email:

# Subject: Order Delay
# Dear Support,
# I placed an order last week, but I haven't received any updates. Can you provide
# an update?
# Thanks,
# John

# Al Response:

# Subject: Update on Your Order
# Dear John,
# Thank you for reaching out. We apologize for the delay. Your order is currently
# being processed and is expected to ship within 2 days. You will receive a
# tracking number once it's shipped.
# Please let us know if you need further assistance.
# Best regards,
# Customer Support


# --------->
# Enhancing the Email Responder

# . Customizing the Tone
# . Multi-Language Email Responses
# . Deploying as an API