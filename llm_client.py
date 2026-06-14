import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("LLM_API_KEY")

if not api_key:
    print("Error: LLM_API_KEY not found in .env file")
    exit()

# Create OpenAI client
client = OpenAI(api_key=api_key)

try:
    # Get prompt from user
    user_prompt = input("Enter your prompt: ")

    # Send request to LLM
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ],
        timeout=30
    )

    # Display response
    print("\nLLM Response:\n")
    print(response.choices[0].message.content)

# Invalid API Key Error
except Exception as e:
    error_message = str(e)

    if "401" in error_message:
        print("\nError: Invalid API Key")

    elif "timeout" in error_message.lower():
        print("\nError: Request timed out. Please try again.")

    else:
        print(f"\nUnexpected Error: {error_message}")