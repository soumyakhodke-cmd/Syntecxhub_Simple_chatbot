import datetime

knowledge_base = {
    "python": "Python is a high-level, interpreted programming language.",
    "ai": "Artificial Intelligence enables machines to simulate human intelligence.",
    "machine learning": "Machine Learning is a subset of AI that learns from data.",
    "chatbot": "A chatbot is a software application that simulates human conversation."
}

greetings = ["hi", "hello", "hey", "good morning", "good evening"]

help_keywords = ["help", "support", "guide"]

small_talk = {
    "how are you": "I'm doing great! Thanks for asking.",
    "what is your name": "I'm a Rule-Based Chatbot.",
    "who created you": "I was created using Python."
}

def log_chat(user, bot):
    with open("chat_log.txt", "a") as file:
        timestamp = datetime.datetime.now()
        file.write(f"[{timestamp}] User: {user}\n")
        file.write(f"[{timestamp}] Bot: {bot}\n\n")

def chatbot_response(user_input):
    user_input = user_input.lower().strip()

    if user_input in greetings:
        return "Hello! How can I assist you today?"

    elif user_input in help_keywords:
        return (
            "I can:\n"
            "- Respond to greetings\n"
            "- Answer small talk questions\n"
            "- Provide information about Python, AI, ML, and Chatbots\n"
            "- Type 'exit' to quit"
        )

    elif user_input in small_talk:
        return small_talk[user_input]

    for topic in knowledge_base:
        if topic in user_input:
            return knowledge_base[topic]

    return "Sorry, I don't understand that. Type 'help' for assistance."

print("=== Simple Rule-Based Chatbot ===")
print("Type 'exit' to quit.\n")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        print("Bot: Goodbye!")
        break

    response = chatbot_response(user)

    print("Bot:", response)

    log_chat(user, response)