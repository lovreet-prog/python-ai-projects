print("=== Simple AI Chatbot ===")
print("Type 'bye' to exit.\n")
while True:
    user_input = input("You: ").lower()

    if user_input == "hello":
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I am doing well. Thanks for asking!")

    elif user_input == "your name":
        print("Bot: I am a simple Python chatbot.")

    elif user_input == "what can you do":
        print("Bot: I can answer simple questions.")

    elif user_input == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand that.")
