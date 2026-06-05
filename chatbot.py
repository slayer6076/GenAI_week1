import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ["OPENROUTER_API_KEY"],
)


class ChatAgent:
    def __init__(
        self,
        model="deepseek/deepseek-v4-flash:free",
        system_prompt="You are a helpful assistant.",
        max_turns=10,
    ):
        self.model = model
        self.max_turns = max_turns

        self.messages = [
            {
                "role": "system",
                "content": system_prompt,
            }
        ]

    def _trim_history(self):
        """
        Keep system message + last N conversation turns.
        Each turn = user + assistant message.
        """
        max_messages = (self.max_turns * 2) + 1

        if len(self.messages) > max_messages:
            self.messages = (
                [self.messages[0]]
                + self.messages[-(max_messages - 1):]
            )

    def send(self, user_message):
        self.messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        self._trim_history()

        response = client.chat.completions.create(
            model=self.model,
            messages=self.messages,
        )

        reply = response.choices[0].message.content

        self.messages.append(
            {
                "role": "assistant",
                "content": reply,
            }
        )

        self._trim_history()

        # Optional: token usage
        if hasattr(response, "usage") and response.usage:
            print(
                f"\n[Tokens Used] "
                f"Prompt={response.usage.prompt_tokens}, "
                f"Completion={response.usage.completion_tokens}, "
                f"Total={response.usage.total_tokens}"
            )

        return reply


def choose_model():
    models = {
        "1": "deepseek/deepseek-v4-flash:free",
        "2": "openai/gpt-4o-mini",
    }

    print("Available Models:")
    print("1. DeepSeek V4 Flash (Free)")
    print("2. GPT-4o Mini")

    choice = input("\nSelect model (1/2): ").strip()

    return models.get(choice, models["1"])


def run_chatbot():
    model = choose_model()

    agent = ChatAgent(
        model=model,
        max_turns=10,
    )

    print("\nChat started. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        try:
            reply = agent.send(user_input)
            print(f"Bot: {reply}\n")

        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    run_chatbot()