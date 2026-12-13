# Experiment No. 8: Rule-Based Chatbot Using Pattern Matching


def get_response(user_input):
    text = user_input.lower().strip(" \t!?.,")  # ignore punctuation: "Bye!" == "bye"

    if text in {"bye", "exit", "quit"} or text.startswith("bye "):
        return "Goodbye!", True
    if "hello" in text or text == "hi" or text.startswith("hi "):
        return "Hello! How can I help you?", False
    if "how are you" in text:
        return "I am fine. How can I help you?", False
    if "what is your name" in text or "your name" in text:
        return "I am a simple AI chatbot.", False
    return "Sorry, I do not understand.", False


print("Simple AI Chatbot (type 'bye' to exit).")
while True:
    user_input = input("You: ")
    response, should_exit = get_response(user_input)
    print("Bot:", response)
    if should_exit:
        break
