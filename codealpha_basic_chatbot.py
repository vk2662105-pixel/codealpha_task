def chatbot():
    print(" BASIC CHATBOT ")
    print("Type 'bye' to exit.\n")

    while True:
        message = input("You: ").lower()

        if message == "hello":
            print("Bot: Hi!")

        elif message == "how are you":
            print("Bot: I'm fine, thanks!")

        elif message == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif message == "who made you":
            print("Bot: I was created using Python.")

        elif message == "bye":
            print("Bot: Goodbye!")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()