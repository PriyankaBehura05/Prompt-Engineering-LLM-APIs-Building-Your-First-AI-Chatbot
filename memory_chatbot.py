import os
from dotenv import load_dotenv
from openai import OpenAI
from openai import AuthenticationError
from openai import APITimeoutError
from openai import APIConnectionError

# Load environment variables
load_dotenv()

api_key = os.getenv("LLM_API_KEY")

if not api_key:
    print("Error: LLM_API_KEY not found in .env file")
    exit()

# Create OpenAI client
client = OpenAI(api_key=api_key)

# Conversation memory
conversation_history = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

print("=" * 60)
print("🤖 Memory Chatbot")
print("Commands:")
print("  exit  - Quit chatbot")
print("  reset - Clear conversation history")
print("=" * 60)

while True:
    try:
        user_message = input("\nYou: ").strip()

        # Exit chatbot
        if user_message.lower() == "exit":
            print("\nAI: Goodbye!")
            break

        # Reset memory
        if user_message.lower() == "reset":
            conversation_history = [
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant."
                }
            ]

            print("\nAI: Conversation history cleared.")
            continue

        # Empty input validation
        if not user_message:
            print("AI: Please enter a message.")
            continue

        # Store user message
        conversation_history.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        # Send full history to LLM
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversation_history
        )

        ai_response = response.choices[0].message.content

        # Store AI response
        conversation_history.append(
            {
                "role": "assistant",
                "content": ai_response
            }
        )

        print(f"\nAI: {ai_response}")

    except AuthenticationError:
        print("\nError: Invalid API Key.")

    except APITimeoutError:
        print("\nError: Request timed out.")

    except APIConnectionError:
        print("\nError: Unable to connect to API.")

    except KeyboardInterrupt:
        print("\n\nAI: Chat ended by user.")
        break

    except Exception as e:
        print(f"\nUnexpected Error: {e}")