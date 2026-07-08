def chatbot():
    print("🤖 Welcome to CodeAlpha Basic Chatbot!")
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Bot: Hello! Welcome to CodeAlpha Basic Chatbot.")

        elif user == "how are you":
            print("Bot: I am fine. Thank you!")

        elif user == "what is your name":
            print("Bot: My name is CodeAlpha Chatbot.")

        elif user == "python":
            print("Bot: Python is a powerful and easy-to-learn programming language.")

        elif user == "what is ai":
            print("Bot: Artificial Intelligence enables machines to learn and make decisions.")

        elif user == "who created python":
            print("Bot: Python was created by Guido van Rossum.")

        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry! I don't know the answer.")

chatbot()