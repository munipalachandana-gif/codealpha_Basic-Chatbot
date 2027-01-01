
# CodeAlpha Internship
# Project 2: Basic Chatbot

def chatbot():
    print("===================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("===================================")
    print("Chatbot: Hi! How can I help you?")
    print("Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "hello":
            print("Chatbot: Hi!")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user_input == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()
