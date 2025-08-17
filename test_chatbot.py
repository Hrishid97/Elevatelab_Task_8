#!/usr/bin/env python3
"""
Test script for the rule-based chatbot
This script demonstrates various responses without requiring user input
"""

import sys
import os

# Add the current directory to the path so we can import chatbot
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from chatbot import get_bot_response

def test_chatbot():
    """Test various inputs and show bot responses"""
    
    test_inputs = [
        "hello",
        "what is your name?",
        "how are you?",
        "what time is it?",
        "what is today's date?",
        "tell me a joke",
        "help",
        "commands",
        "thank you",
        "calculate 5 + 3",
        "what is the weather like?",
        "goodbye"
    ]
    
    print("🧪 Testing ChatBot Responses")
    print("=" * 40)
    
    for user_input in test_inputs:
        response = get_bot_response(user_input)
        print(f"Input: {user_input}")
        print(f"Bot: {response}")
        print("-" * 40)

if __name__ == "__main__":
    test_chatbot()
