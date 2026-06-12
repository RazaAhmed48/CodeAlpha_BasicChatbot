# Simple Rule-Based Chatbot

def chatbot():
    print("=================================")
    print("      Welcome to ChatBot")
    print("Type 'bye' to end the chat.")
    print("=================================")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user_input == "what is your name":
            print("Bot: My name is CodeAlpha ChatBot.")

        elif user_input == "help":
            print("Bot: You can say hello, how are you, what is your name, or bye.")

        elif user_input == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")


chatbot()