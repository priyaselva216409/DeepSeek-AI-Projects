import requests
import gradio as gr

# DeepSeek API URL
OLLAMA_URL = "http://localhost:11434/api/generate"

# Sample FAQ Database
FAQ_DB = {
    "order tracking": "You can track your order by logging into your account and navigating to 'My Orders'.",
    "return policy": "We accept returns within 30 days. Visit our Returns page to initiate a return.",
    "customer support contact": "You can reach customer support at support@example.com or call us at +1-800-555-1234.",
    "payment methods": "We accept Visa, MasterCard, PayPal, and Apple Pay for secure transactions.",
    "shipping details": "Orders are processed within 24 hours. Standard shipping takes 3-5 business days."
}

def chatbot_response(user_query, language="English"):
    """
    Uses DeepSeek AI to answer customer queries by matching them with predefined FAQ responses.
    """
    prompt = f"Find the best match from the FAQ database for this customer query:\n\n'{user_query}'\n\n" \
             f"Available FAQs: {list(FAQ_DB.keys())}\n" \
             f"Provide a response based on the closest matching FAQ in {language}."

    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }


    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        # return "I'm sorry, I couldn't find an answer. Please contact support@example.com for further assistance."
        ai_response = response.json().get("response", "I'm sorry, I don't have an answer for that.")
        return FAQ_DB.get(ai_response.lower(), ai_response)  # Return AI response or predefined answer
    else:
        return "Sorry, I couldn't process your request."



# Create Gradio interface
interface = gr.Interface(
    fn=chatbot_response,
    inputs=gr.Textbox(lines=2, placeholder="Ask your customer support question..."),
    outputs=gr.Textbox(label="Chatbot Response"),
    title="AI-Powered Customer Support Chatbot",
    description="Ask a question, and the AI will respond with the best-matching FAQ answer."
)

# Launch the web app
if __name__ == "__main__":
    interface.launch()





# # Test Customer Support Chatbot
# if __name__ == "__main__":
#     sample_query = "How can I return a product?"
#     print("### Chatbot Response ###")
#     print(chatbot_response(sample_query))


# ---->
# Why Use an Al-Powered Chatbot for Customer Support?

# . Instant Responses
# · 24/7 Availability
# . Cost-Effective
# . Consistent Answers
# . Improves Customer Satisfaction

# Common Use Cases

# · E-commerce support (order tracking, returns, product details).
# . Banking & finance (account issues, transactions, FAQs).
# · Healthcare (appointment booking, symptoms checker).
# .Telecom (billing, plan details, troubleshooting).
# .Education (course inquiries, deadlines, policies).

# ------>

# How the Customer Support Chatbot Works

# . Receive a user query (e.g., "How can I track my order?")
# · Analyze intent using DeepSeek Al
# · Fetch an appropriate response from predefined FAQs

# . Return the response to the user

# . Example: Customer Query
# . User: How do I return a product?
# . Al Response: To return a product, visit our Returns page, enter your order ID, and follow
# the instructions. Returns are accepted within 30 days.


