#!/usr/bin/env python3
"""
Rule-Based Chatbot using if-else statements
A simple chatbot that responds to user inputs based on predefined rules
"""

def get_bot_response(user_input):
    """
    Generate bot response based on user input using if-elif-else statements
    
    Args:
        user_input (str): The user's message
    
    Returns:
        str: The bot's response
    """
    # Convert input to lowercase for case-insensitive matching
    user_input = user_input.lower().strip()
    
    # Greetings
    if user_input in ['hello', 'hi', 'hey', 'greetings', 'good morning', 'good afternoon', 'good evening']:
        return "Hello! I'm a simple chatbot. How can I help you today?"
    
    # Name-related queries
    elif 'name' in user_input:
        if 'your' in user_input:
            return "My name is ChatBot. I'm here to assist you!"
        elif 'my' in user_input:
            return "Nice to meet you! What's your name?"
        else:
            return "That's a nice name!"
    
    # How are you
    elif 'how are you' in user_input or 'how do you do' in user_input:
        return "I'm doing great! Thanks for asking. How are you?"
    
    # Time-related queries
    elif 'time' in user_input:
        import datetime
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"
    
    # Date-related queries
    elif 'date' in user_input:
        import datetime
        current_date = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {current_date}"
    
    # Help commands
    elif 'help' in user_input or 'what can you do' in user_input:
        return """I can help you with:
- Greetings and basic conversation
- Tell you the current time and date
- Answer simple questions
- Provide information about myself
- Say goodbye when you're done
Type 'commands' to see available commands!"""
    
    # Available commands
    elif 'commands' in user_input:
        return """Available commands:
- hello/hi/greetings
- what is your name?
- how are you?
- what time is it?
- what is today's date?
- help
- goodbye/bye/exit"""
    
    # Jokes
    elif 'joke' in user_input or 'funny' in user_input:
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!"
        ]
        import random
        return random.choice(jokes)
    
    # Weather (simulated response)
    elif 'weather' in user_input:
        return "I don't have access to real-time weather data, but I hope it's nice wherever you are!"
    
    # Math questions
    elif any(word in user_input for word in ['calculate', 'math', 'plus', 'minus', 'multiply', 'divide']):
        return "I can help with basic math! Try asking me to calculate something like '2 + 2' or '5 * 3'"
    
    # Specific math calculations
    elif '+' in user_input or '-' in user_input or '*' in user_input or '/' in user_input:
        try:
            # Simple math evaluation
            result = eval(user_input)
            return f"The result is: {result}"
        except:
            return "I couldn't understand that calculation. Please use simple numbers and operators like +, -, *, /"
    
    # Thank you
    elif 'thank' in user_input or 'thanks' in user_input:
        return "You're very welcome! Is there anything else I can help you with?"
    
    # Goodbye
    elif user_input in ['bye', 'goodbye', 'exit', 'quit', 'see you', 'talk later']:
        return "Goodbye! It was nice chatting with you. Have a great day!"
    
    # Default response for unrecognized input
    else:
        return "I'm not sure how to respond to that. Try asking me about the time, date, or type 'help' to see what I can do!"

def chat():
    """
    Main chat function that handles the conversation loop
    """
    print("=" * 50)
    print("🤖 Welcome to Simple ChatBot!")
    print("Type 'help' for available commands or 'bye' to exit")
    print("=" * 50)
    
    while True:
        # Get user input
        user_input = input("\nYou: ").strip()
        
        # Check for empty input
        if not user_input:
            print("Bot: Please say something!")
            continue
        
        # Get bot response
        bot_response = get_bot_response(user_input)
        print(f"Bot: {bot_response}")
        
        # Exit condition
        if user_input.lower().strip() in ['bye', 'goodbye', 'exit', 'quit']:
            break

def main():
    """
    Main function to run the chatbot
    """
    try:
        chat()
    except KeyboardInterrupt:
        print("\n\nBot: Goodbye! Thanks for chatting.")
    except EOFError:
        print("\nBot: Goodbye! Thanks for chatting.")

if __name__ == "__main__":
    main()
