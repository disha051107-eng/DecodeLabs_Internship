while True:
    user = input("You: ")

    if user == "hi":
        print("Bot: Hello!")
    
    elif user == "how are you": 
        print("Bot: I am fine!")

    elif user == "what is your name?":
        print("Bot: my name is _!")

    elif user == "I have a question?":
        print("Bot: what question do you have?!")  

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: I don't understand.")