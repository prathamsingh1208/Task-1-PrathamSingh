# Rule based chatbot - DecodeLabs AI Internship, Project 1
# The bot only answers things that I have written rules for.

# all the questions the bot knows and its answers
replies = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! What's up?",
    "good morning": "Good morning! Have a great day.",
    "what is your name": "My name is Decode Bot.",
    "who are you": "I am Decode Bot, a small chatbot made with Python.",
    "what is ai": "AI means making computers do things that normally need human intelligence.",
    "what is a chatbot": "A chatbot is a program that can talk to a user.",
    "what can you do": "I can answer a few basic questions. Type help to see them.",
    "thanks": "No problem!",
    "thank you": "You are welcome!",
}

exit_words = ["bye", "exit", "quit"]


def clean_text(text):
    # make everything lowercase, remove extra spaces and ? ! . at the end
    text = text.lower().strip()
    text = text.rstrip("?!.")
    return text.strip()


print("Decode Bot: Hello! Type 'help' to see what I know or 'bye' to exit.")

while True:
    user_input = input("You: ")
    user_input = clean_text(user_input)

    if user_input in exit_words:
        print("Decode Bot: Bye! See you soon.")
        break
    elif user_input == "":
        print("Decode Bot: Please type something.")
    elif user_input == "help":
        print("Decode Bot: You can ask me these things:")
        for question in replies:
            print("  -", question)
        print("  - how are you")
    elif user_input == "how are you":
        print("Decode Bot: I am fine! How are you? (good / bad)")
        mood = clean_text(input("You: "))
        if mood == "good":
            print("Decode Bot: That's great to hear!")
        elif mood == "bad":
            print("Decode Bot: Oh no, I hope you feel better soon.")
        else:
            print("Decode Bot: Okay, thanks for telling me.")
    else:
        # if the input is not in the dictionary, send the default reply
        print("Decode Bot:", replies.get(user_input, "Sorry, I do not understand. Type 'help'."))
