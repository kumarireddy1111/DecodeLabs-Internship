# Rule-Based Chatbot
# Author: Teja
# Description: A simple chatbot that responds to predefined user inputs
# using if-else conditions and runs continuously until the user exits.

print("=" * 50)
print("      Welcome to the Rule-Based Chatbot")
print("-" * 50)
print("Type 'exit', 'bye', or 'quit' to end the chat.")
print("=" * 50)

while True:
    user_input = input("\nYou: ").lower().strip()

    # Exit Commands
    if user_input == "exit" or user_input == "bye" or user_input == "quit":
        print("Bot: Goodbye! Have a great day.")
        break

    # Greetings
    elif user_input == "hi" or user_input == "hello" or user_input == "hey":
        print("Bot: Hello! How can I help you today?")

    elif user_input == "good morning":
        print("Bot: Good morning! Hope you have a wonderful day.")

    elif user_input == "good afternoon":
        print("Bot: Good afternoon! How is your day going?")

    elif user_input == "good evening":
        print("Bot: Good evening! How can I assist you?")

    # Personal Questions
    elif user_input == "how are you":
        print("Bot: I am doing well. Thank you for asking!")

    elif user_input == "what is your name":
        print("Bot: I am a Rule-Based Chatbot.")

    elif user_input == "who created you":
        print("Bot: I was created using Python and if-else logic.")

    # Education Related
    elif user_input == "what is python":
        print("Bot: Python is a popular programming language known for its simplicity.")

    elif user_input == "what is ai":
        print("Bot: AI stands for Artificial Intelligence, which enables machines to mimic human intelligence.")

    elif user_input == "what is machine learning":
        print("Bot: Machine Learning is a branch of AI that allows systems to learn from data.")

    # Date and Time Queries
    elif user_input == "what day is today":
        print("Bot: I cannot check the current day without additional modules.")

    elif user_input == "what time is it":
        print("Bot: I cannot check the current time without additional modules.")

    # General Questions
    elif user_input == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user_input == "thank you":
        print("Bot: You're welcome!")

    elif user_input == "thanks":
        print("Bot: Happy to help!")

    elif user_input == "help":
        print("Bot: You can ask me about Python, AI, greetings, or tell me to exit.")

    # Default Response
    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")