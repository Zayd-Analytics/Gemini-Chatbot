# Chatbot Learning Guide

This repository contains step-by-step exercises to learn how to build a chatbot using Google's Gemini API.

## Prerequisites

1. **Python 3.7+** installed
2. **Google AI API Key** - Get one from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. **Required packages** - Install with: `pip install -r requirements.txt`

## Setup

1. Create a `.env` file in the project root:
```
GEMINI_API_KEY=your_api_key_here
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Learning Path

### Step 1: Basic API Setup (`step1_basic_setup.py`)
- Learn to initialize the Gemini API client
- Make your first API call
- Understand basic configuration parameters
- **Fill in the blanks** to complete the setup

### Step 2: Conversation History (`step2_conversation_history.py`)
- Add conversation memory to your chatbot
- Build context from previous messages
- Maintain conversation flow
- **Fill in the blanks** to implement history

### Step 3: Interactive Chat (`step3_interactive_chat.py`)
- Create an interactive chat interface
- Handle user commands (quit, clear, history)
- Implement proper error handling
- **Fill in the blanks** to complete the chat loop

### Final Solution (`complete_chatbot_solution.py`)
- Complete, working chatbot implementation
- Reference solution after completing exercises
- All features implemented and tested

## How to Use

1. Start with `step1_basic_setup.py`
2. Fill in the blanks marked with `_____`
3. Run each step to test your progress
4. Move to the next step only after completing the current one
5. Use `complete_chatbot_solution.py` as reference

## Key Concepts Learned

- **API Integration**: How to connect to external AI services
- **State Management**: Maintaining conversation history
- **User Interface**: Building interactive command-line applications
- **Error Handling**: Graceful handling of API errors and user input
- **Configuration**: Tuning AI model parameters for better responses

## Tips for Success

- Read the hints in the comments carefully
- Test each step before moving to the next
- Don't peek at the solution until you've tried the exercises
- Experiment with different temperature and token settings
- Try adding your own features to the final chatbot
