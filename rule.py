responses ={
    "hi":"how are",
    "hello":"fine!",
    "bye":"Goodbye!"
}
while True:
    user_input=input("You:").lower()
    if user_input=="exit":
        print("Chatbot:Goodbye!")
        break
    elif user_input in responses:
        print("chatbot:",responses[user_input])
    else:
        print("chatbot:I don't understand")