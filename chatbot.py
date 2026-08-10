def get_reply(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        reply = "Hi there! How can I help you?"
    elif "how are you" in user_input:
        reply = "I'm fine, thank you! What about you?"
    elif "your name" in user_input:
        reply = "I am a simple chatbot made using Python."
    elif "help" in user_input:
        reply = "Sure, tell me what problem you are facing."
    elif "thanks" in user_input or "thank you" in user_input:
        reply = "You're welcome!"
    elif "bye" in user_input:
        reply = "Goodbye! Have a nice day."
    else:
        reply = "Sorry, I did not understand that. Can you rephrase?"

    return reply


def start_chat():
    print("=====================================")
    print(" Simple Chatbot (type 'bye' to exit) ")
    print("=====================================")

    while True:
        user_input = input("You: ")

        reply = get_reply(user_input)
        print("Bot:", reply)

        if "bye" in user_input.lower():
            break


start_chat()
