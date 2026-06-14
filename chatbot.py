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

print("=" * 50)
print("🤖 AI Chatbot Started")
print("Type 'exit' to quit")
print("=" * 50)

while True:
    try:
        # User input
        user_message = input("\nYou: ").strip()

        # Exit command
        if user_message.lower() in ["exit", "quit", "bye"]:
            print("\nAI: Goodbye! Have a great day.")
            break

        # Empty input check
        if not user_message:
            print("AI: Please enter a message.")
            continue

        # Send message to LLM
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "user",
                    "content": user_message
                }
            ]
        )

        # Display AI response
        ai_reply = response.choices[0].message.content

        print(f"\nAI: {ai_reply}")

    except AuthenticationError:
        print("\nError: Invalid API Key. Check your .env file.")

    except APITimeoutError:
        print("\nError: Request timed out. Please try again.")

    except APIConnectionError:
        print("\nError: Unable to connect to the API.")

    except KeyboardInterrupt:
        print("\n\nAI: Chat ended by user.")
        break

    except Exception as e:
        print(f"\nUnexpected Error: {e}")