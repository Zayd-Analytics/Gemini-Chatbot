"""
STEP 1: Basic API Setup and Simple Response
===========================================

In this step, you'll learn how to:
1. Set up the Google Gemini API client
2. Make your first API call
3. Handle basic configuration
4. Python basics: imports, functions, variables, conditionals
5. Error handling with try-except blocks
"""

# ✅ Imports
from google import genai  
from google.genai import types  
import os  
from dotenv import load_dotenv  

# ✅ Load environment variables
load_dotenv()

def setup_gemini_client():
    """
    Initialize the Gemini API client
    """
    api_key = os.getenv("GEMINI_API_KEY")  # Fetch API key
    
    if not api_key:  # Check if key is missing
        raise ValueError("API key not found in environment variables. Please check your .env file.")
    
    # Initialize client
    client = genai.Client(api_key=api_key)
    return client

def get_simple_response(client, user_message):
    """
    Get a response from Gemini for a single message
    """
    response = client.models.generate_content(
        model="gemini-1.5-flash",  # ✅ updated model name (faster + latest)
        contents=user_message,
        config=types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(thinking_budget=0),
            temperature=0.7,
            max_output_tokens=256
        ),
    )
    
    return response.text  # Return only the AI response text

def main():
    """
    Test the basic setup
    """
    print("🤖 Testing Basic Gemini Setup")
    print("-" * 30)
    
    try:
        client = setup_gemini_client()
        print("✅ Client initialized successfully!")
        
        test_message = "Hello! Can you explain what AI is in one sentence?"
        print(f"📤 Sending: {test_message}")
        
        response = get_simple_response(client, test_message)
        print(f"📥 Response: {response}")
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("💡 Make sure you have:")
        print("   1. Created a .env file with GEMINI_API_KEY=your_api_key_here")
        print("   2. Installed packages: pip install python-dotenv google-genai")

if __name__ == "__main__":
    main()
