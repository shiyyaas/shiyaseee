# Main loop

# Configurations
from thinking import get_response
print("Chatbot online. Type 'exit' to quit.\n")

while True:
    # Getting user input
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break

    # Sending into thinking.py and getting response
    reply = get_response(user_input)

    # Displaying the response
    print("Bot:", reply)