import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env.local file
load_dotenv(".env.local")

def main():
    # Initialize the client. It will automatically use the GEMINI_API_KEY environment variable.
    # Note: Make sure you have a .env.local file with GEMINI_API_KEY=your_api_key_here
    try:
        client = genai.Client()
    except Exception as e:
        print(f"Error initializing client: {e}")
        print("Please ensure your GEMINI_API_KEY is natively set or present in the .env.local file.")
        return

    # Start a chat session using the gemini-2.5-flash model
    # Chat sessions automatically manage the conversation history for multi-turn chats
    print("🤖 ChatBot started. Type 'quit' or 'exit' to end the conversation.\n")
    try:
        chat = client.chats.create(model="gemini-2.5-flash")
    except Exception as e:
        print(f"Failed to create chat: {e}")
        return

    while True:
        try:
            user_input = input("You: ")
            
            # Check for generic exit commands
            if user_input.strip().lower() in ['quit', 'exit']:
                print("Bot: Goodbye! 👋")
                break
                
            # Skip empty inputs
            if not user_input.strip():
                continue

            # Send the message to the model
            response = chat.send_message(user_input)
            
            # Print the model's response
            print(f"Bot: {response.text}")
            
        except KeyboardInterrupt:
            print("\nBot: Goodbye! 👋")
            break
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()
