"""
STEP 3: Building the Interactive Chat Loop
==========================================

In this step, you'll learn how to:
1. Create an interactive chat interface
2. Handle user commands and special inputs
3. Implement proper error handling and exit conditions
4. While loops and infinite loops
5. User input with input() function
6. String methods (.lower(), .strip())
7. List membership testing with 'in' operator
8. Control flow with break, continue statements
9. Exception handling for user input
"""

from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

class InteractiveChatbot:
    """
    An interactive chatbot with command handling
    """
    
    def __init__(self, api_key=None):
        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY")
        
        if api_key is None:
            raise ValueError("GEMINI_API_KEY not found")
        
        self.client = genai.Client(api_key=api_key)
        self.conversation_history = []
        self.model = "gemini-1.5-flash"
    
    def add_to_history(self, role, content):
        self.conversation_history.append({"role": role, "content": content})
    
    def build_context(self, max_messages=10):
        context = ""
        recent_messages = self.conversation_history[-max_messages:]
        for message in recent_messages:
            if message["role"] == "user":
                context += f"User: {message['content']}\n"
            else:
                context += f"Assistant: {message['content']}\n"
        return context
    
    def get_response(self, user_input):
        try:
            self.add_to_history("user", user_input)
            context = self.build_context()
            full_prompt = f"{context}User: {user_input}\nAssistant:"
            
            response = self.client.models.generate_content(
                model=self.model,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    thinking_config=types.ThinkingConfig(thinking_budget=0),
                    temperature=0.7,
                    max_output_tokens=1000
                ),
            )
            
            self.add_to_history("assistant", response.text)
            return response.text
            
        except Exception as e:
            return f"Sorry, I encountered an error: {str(e)}"
    
    def clear_history(self):
        self.conversation_history = []
        print("Conversation history cleared!")
    
    def show_history(self):
        if not self.conversation_history:
            print("No conversation history yet.")
            return
        print("\n--- Conversation History ---")
        for i, message in enumerate(self.conversation_history, 1):
            role = "You" if message["role"] == "user" else "Bot"
            print(f"{i}. {role}: {message['content']}")
        print("--- End History ---\n")
    
    def run_chat(self):
        print("🤖 Welcome to Interactive Chatbot!")
        print("Type 'quit', 'exit', or 'bye' to end the conversation")
        print("Type 'clear' to clear conversation history")
        print("Type 'history' to see conversation history")
        print("-" * 50)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['quit', 'exit', 'bye', 'q']:
                    print("👋 Goodbye! Thanks for chatting!")
                    break
                
                if user_input.lower() == 'clear':
                    self.clear_history()
                    continue
                
                if user_input.lower() == 'history':
                    self.show_history()
                    continue
                
                if not user_input:
                    print("Please enter a message.")
                    continue
                
                print("Bot: ", end="", flush=True)
                response = self.get_response(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\n\n👋 Goodbye! Thanks for chatting!")
                break
            except Exception as e:
                print(f"An error occurred: {str(e)}")

def main():
    try:
        chatbot = InteractiveChatbot()
        chatbot.run_chat()
    except Exception as e:
        print(f"❌ Failed to start chatbot: {str(e)}")
        print("💡 Make sure you have:")
        print("   1. Created a .env file with your GEMINI_API_KEY")
        print("   2. Installed required packages: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
