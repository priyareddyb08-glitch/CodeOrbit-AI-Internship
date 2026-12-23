"""
Rule-Based Chatbot
A beginner-friendly chatbot that responds using predefined keywords and rules.
Run: python chatbot.py
"""

def get_response(user_message):
    message = user_message.lower().strip()

    # Greeting rules
    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you today?"

    # Common conversation rules
    elif "your name" in message or "who are you" in message:
        return "I am OrbitBot, a simple rule-based chatbot."

    elif "how are you" in message:
        return "I'm doing well, thank you! How are you?"

    elif "internship" in message:
        return "An internship is a learning opportunity to gain practical experience."

    elif "python" in message:
        return "Python is a beginner-friendly programming language."

    elif "thank" in message:
        return "You're welcome! Happy to help."

    elif any(word in message for word in ["bye", "goodbye", "exit"]):
        return "Goodbye! Have a great day."

    # Fallback rule for unknown input
    else:
        return "I'm not sure I understand. Could you please ask in a different way?"


def main():
    print("OrbitBot: Hello! I am OrbitBot. Type 'bye' to end the chat.")
    while True:
        user_message = input("You: ")
        response = get_response(user_message)
        print("OrbitBot:", response)

        if any(word in user_message.lower().strip() for word in ["bye", "goodbye", "exit"]):
            break


if __name__ == "__main__":
    main()
