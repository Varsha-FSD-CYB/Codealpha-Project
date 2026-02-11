def chatbot_response(user_input):
    user_input = user_input.lower()

    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."


print("Chatbot is running..." )

while True:
    user = input("You: ")
    reply = chatbot_response(user)
    print("Bot:", reply)

    if user.lower() == "bye":
        break

