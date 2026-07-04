from openai import APIError, AuthenticationError, OpenAI, RateLimitError
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise SystemExit("Missing OPENAI_API_KEY. Add it to your .env file and try again.")

client = OpenAI(api_key=api_key)
messages=[
    {
        "role": "system",
        "content": "YOU ARE A HELPFUL ASSISTANT"
    }
]
print("Welcome to the chatbot! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Bot: Goodbye!")
        break
    messages.append({
        "role": "user",
        "content": user_input
    })
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
    except RateLimitError as error:
        error_code = getattr(error, "code", None)
        if error_code == "insufficient_quota":
            print("Bot: Your OpenAI API quota is used up. Check billing/credits, then try again.")
        else:
            print("Bot: Rate limit reached. Please wait a moment and try again.")
        messages.pop()
        continue
    except AuthenticationError:
        print("Bot: Your API key was rejected. Check OPENAI_API_KEY in your .env file.")
        messages.pop()
        continue
    except APIError as error:
        print(f"Bot: OpenAI API error: {error}")
        messages.pop()
        continue
    bot_reply =response.choices[0].message.content
    print("bot:", bot_reply)
    messages.append({
        "role": "assistant",
        "content": bot_reply
    })
    
    
