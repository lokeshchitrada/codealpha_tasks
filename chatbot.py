print("Chatbot started. Type 'bye' to exit.")

while True:
    user = input("You: ").lower().strip()

    if user == "hello":
        print("Bot: Hi")
    elif user == "how are you":
        print("Bot: I am fine")
    elif user == "my name is nani":
        print("Bot: Nice to meet you, Nani")
    elif user == "what is your name":
        print("Bot: I am a chatbot")
    elif user == "i need your help":
        print("Bot: Don't worry, tell me your problem")
    elif user == "thank you":
        print("Bot: Welcome")
    elif user == "bye":
        print("Bot: Bye")
        break
    else:
        print("Bot: I do not understand")