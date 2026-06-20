import requests
import gradio as gr

# DeepSeek API URL
OLLAMA_URL = "http://localhost:11434/api/generate"

def debug_code(code_snippet, language="Python"):
    prompt = f"Debug and optimize the following {language} code:\n\n{code_snippet}\n\n" \
             "Provide a fixed version with explanations."

    # prompt = f"Explain the following {language} code in simple terms:\n\n{code_snippet}"

    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)
    return response.json().get("response", "No debugging suggestions available.")


def complete_code(code_snippet, language="Python"):
    """
    Uses DeepSeek AI to provide code completions and suggestions.
    """
    prompt = f"Complete the following {language} code snippet:\n\n{code_snippet}\n\n" \
             "Provide a clean, efficient, and correct implementation."

    payload = {
        "model": "deepseek-r1",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json().get("response", "No code suggestion available.")
    else:
        return f"Error: {response.text}"

# Create Gradio interface
interface = gr.Interface(
    fn=complete_code,
    inputs=[
        gr.Textbox(lines=5, placeholder="Paste incomplete code here"),
        gr.Dropdown(["Python", "JavaScript", "Java", "C++"], label="Select Language"),
    ],
    outputs=gr.Textbox(label="AI-Suggested Code"),
    title="AI-Powered Code Auto-Completer",
    description="Enter an incomplete code snippet, and AI will complete it."
)

# Launch the web app
if __name__ == "__main__":
    interface.launch()


# # Test Code Auto-Completer
# if __name__ == "__main__":
#     test_code = "def fibonacci(n):"
#     print("### AI-Suggested Code ###")
#     print(complete_code(test_code))


# ----------->

# Why Use an Al Coding Assistant?

# · Speeds Up Development
# . Reduces Errors
# . Improves Code Quality
# . Works with Multiple Languages
# . Enhances Learning

#   Common Use Cases

# . Auto-completing functions and loops.
# · Providing real-time syntax suggestions.
# · Refactoring code for better readability.
# .Generating boiterplate code and templates.
# .Helping beginners understand coding concepts.

# -------->
# # How the Al Coding Assistant Works

# # . Receive an incomplete code snippet or query
# # . Analyze the syntax and intent
# # · Suggest completions, optimizations, or debugging help
# # . Return the suggested code block


# --------->
# Enhancing the Code Auto-Completer

# · Debugging and Optimizing Code
# . Code Commenting and Explanation
# . Deploying as an API

# --------->
# Why Use an Al SQL Query Generator?

# · Simplifies Database Queries
# . Saves Time
# . Enhances Productivity
# · Supports Multiple Databases
# . Optimizes Query Performance

# Common Use Cases
# . Generating reports from databases.
# · Querying customer and sales data.
# · Analyzing financial transactions.
# . Retrieving healthcare records from databases.
# · Automating SQL queries for data science projects.


# ---------->
# How the Al SQL Query Generator Works

# . Receive a natural language query
# · Analyze the intent and required SQL operation
# · Generate an optimized SQL statement
# . Return the SQL query for execution
# . Example: Converting a Natural Language Query to SQL
# . User Input: Get the top 5 highest-paid employees from the employee table.
# . Al-Generated SQL Query:
# SELECT name, salary FROM employee ORDER BY salary DESC LIMIT 5;

# ------------>
# Enhancing the SQL Query Generator

# · SQL Optimization & Index Suggestions
# . Multi-Database Compatibility
# . Deploying as an API