"""
STEP 2: Adding Conversation History
===================================

Now the bot can:
1. Store conversation history
2. Build context from previous messages
3. Maintain conversation flow
"""

from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

class ChatbotWithHistory:
    """
    A chatbot class that maintains conversation history
    """
    
    def __init__(self, api_key=None):
        if api_key is None:
            api_key = os.getenv("GEMINI_API_KEY")
        
        if api_key is None:
            raise ValueError("GEMINI_API_KEY not found")
        
        self.client = genai.Client(api_key=api_key)
        self.conversation_history = []
        self.model = "gemini-1.5-flash"  # ⚡ latest stable + fast
    
    def add_to_history(self, role, content):
        """
        Add a message to conversation history
        """
        message_dict = {
            "role": role,       # e.g. "user" or "assistant"
            "content": content  # actual text
        }
        self.conversation_history.append(message_dict)
    
    def build_context(self, max_messages=10):
        """
        Build conversation context from history
        """
        context = ""
        recent_messages = self.conversation_history[-max_messages:]  # last N messages
        
        for message in recent_messages:
            if message["role"] == "user":
                context += f"User: {message['content']}\n"
            else:
                context += f"Assistant: {message['content']}\n"
        
        return context
    
    def get_response(self, user_input):
        """
        Get response with conversation context
        """
        try:
            # add user input
            self.add_to_history("user", user_input)
            
            # build context
            context = self.build_context()
            full_prompt = f"{context}User: {user_input}\nAssistant:"
            
            # call Gemini API
            response = self.client.models.generate_content(
                model=self.model,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    thinking_config=types.ThinkingConfig(thinking_budget=0),
                    temperature=0.7,
                    max_output_tokens=1000
                ),
            )
            
            # add assistant reply
            self.add_to_history("assistant", response.text)
            
            return response.text
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    def show_history(self):
        """
        Display conversation history
        """
        if not self.conversation_history:
            print("No conversation history yet.")
            return
        
        print("\n--- Conversation History ---")
        for i, message in enumerate(self.conversation_history, 1):
            role = "You" if message["role"] == "user" else "Bot"
            print(f"{i}. {role}: {message['content']}")
        print("--- End History ---\n")

def main():
    """
    Test conversation history
    """
    print("🤖 Testing Conversation History")
    print("-" * 35)
    
    try:
        chatbot = ChatbotWithHistory()
        
        messages = [
            "Hi, my name is Alex. What's your name?",
            "Nice to meet you! What can you help me with?",
            "Can you remember my name from earlier?"
        ]
        
        for i, message in enumerate(messages, 1):
            print(f"\n--- Message {i} ---")
            print(f"You: {message}")
            response = chatbot.get_response(message)
            print(f"Bot: {response}")
        
        chatbot.show_history()
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")

# Run only if script is executed directly
if __name__ == "__main__":
    main()
