1.
# 🤖 Gemini Chatbot

A Streamlit-based chatbot using Google Gemini API. Supports:

- Unique session ID for each user
- Conversation history
- Automatic session logging in `logs/` folder
- Clear chat button
- Retry handling for server overload (503 errors)
- Ready for deployment on Streamlit Community Cloud

1. Clone the repository:
```bash
git clone <your_repo_url>
cd gemini-chatbot

2.Create virtual environment (optional):
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3.Install dependencies:
pip install -r requirements.txt

4.Add .env file with your Gemini API key:
GEMINI_API_KEY=your_api_key_here

5.Run locally:
streamlit run app.py
