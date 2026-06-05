Week 1 Submission – Multi-Turn Chatbot
Overview
In this assignment, I built a simple chatbot using Python, OpenRouter, and the OpenAI SDK. The chatbot accepts user input from the terminal, sends it to an LLM through the OpenRouter API, and displays the generated response.
Setup
•	Created an OpenRouter account and generated an API key.
•	Stored the API key in a .env file.
•	Added .env to .gitignore for security.
•	Created a Python virtual environment and installed:
o	openai
o	python-dotenv
Single-Turn Chatbot (test.py)
I first created a simple script that sends a single prompt to the model and prints the response. This helped me understand how API requests and responses work.
Multi-Turn Chatbot (chatbot.py)
I extended the script into a chatbot that maintains conversation history using a messages list containing system, user, and assistant roles.
The chatbot:
•	Accepts user input continuously.
•	Sends the full conversation history to the model.
•	Stores both user and assistant messages.
•	Supports an exit command to end the session.
Key Learning: Stateless APIs
The most important concept I learned is that LLM APIs are stateless. The model does not remember previous conversations on its own. Memory is created by sending the entire conversation history with every request.
For example, if I tell the chatbot my name and later ask for it, the model can answer only because the earlier message is included in the history.
Additional Work
I also experimented with:
•	Model selection before starting the chat.
•	Limiting conversation history using a rolling buffer.
•	Inspecting API responses and token usage.
Challenges Faced
PowerShell Execution Policy
While activating the virtual environment, PowerShell blocked script execution. I learned how Windows execution policies affect Python virtual environments and worked around the issue.
Model Availability
I initially tried using a DeepSeek model from the assignment examples, but OpenRouter returned a “No endpoints found” error. I switched to openai/gpt-4o-mini, which worked successfully.
Takeaways
This assignment helped me understand:
•	How APIs work.
•	How to securely manage API keys.
•	How LLM chat completion APIs are used.
•	The purpose of system, user, and assistant roles.
•	How conversation memory is implemented using message history.
•	Basic debugging of environment and model-related issues.
