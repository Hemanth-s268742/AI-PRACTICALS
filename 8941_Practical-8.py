
# Practical 8: Mini AI Chatbot Prototype
# Using Text Classification and Rule-Based Responses

print("====================================")
print("       MINI AI CHATBOT")
print("====================================")
print("Hello! I am your AI Chatbot.")
print("You can ask me about studies, AI, or practicals.")
print("Type 'exit' to stop the chatbot.")

# Define chatbot responses
responses = {
    "greeting": "Hello! How can I help you today?",

    "study": "You should create a study timetable and practice daily.",

    "ai": "Artificial Intelligence enables machines to perform tasks that normally require human intelligence.",

    "practical": "A practical is a hands-on activity used to understand programming concepts.",

    "thanks": "You are welcome! Happy to help you.",

    "goodbye": "Goodbye! Have a great day."
}

# Define keywords for text classification
keywords = {
    "greeting": ["hello", "hi", "hey"],
    "study": ["study", "exam", "marks", "learning"],
    "ai": ["ai", "artificial intelligence", "machine learning"],
    "practical": ["practical", "program", "python", "coding"],
    "thanks": ["thanks", "thank you"],
    "goodbye": ["bye", "exit"]
}

# Function to classify user message
def classify_message(message):

    message = message.lower()

    for category, words in keywords.items():
        for word in words:
            if word in message.split() or word in message:
                return category, word

    return "unknown", None


# Chatbot interaction
while True:

    user_input = input("\nYou: ").strip()

    if user_input == "":
        print("Bot: Please enter a message.")
        continue

    # Classify the message
    category, matched_word = classify_message(user_input)

    # Generate response
    if category == "unknown":
        print("Bot: Sorry, I don't understand. Please ask something else.")

    else:
        print("Bot:", responses[category])

        # Explain the classification
        print("Category:", category)
        print("Matched Keyword:", matched_word)

    # Exit condition
    if category == "goodbye":
        break

print("\nChatbot session ended.")
