# Simple Chatbot Program

print("Hello! I am your chatbot.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ")

    # Check if input is empty
    if user_input.strip() == "":
        print("Bot: Please enter something.")
        continue

    # Process input
    user_input = user_input.lower().strip()

    # Check for exit
    if user_input == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    # Match known commands
    elif user_input == "hello":
        print("Bot: Hi there!")
    elif user_input == "how are you":
        print("Bot: I'm just code, but I'm doing great!")
    elif user_input == "what is your name":
        print("Bot: I am a simple Python chatbot.")
    elif user_input == "help":
        print("Bot: You can say hello, ask my name, or type bye to exit.")
    else:
        print("Bot: Sorry, I don't understand that.")