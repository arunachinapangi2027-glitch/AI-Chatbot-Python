from datetime import datetime
import random

# Open file to save chat history
chat_file = open("chat_history.txt", "a", encoding="utf-8")

print("=" * 50)
print("         AI CHATBOT USING PYTHON")
print("=" * 50)

name = input("🤖 Hello! What is your name? ")
welcome = f"Nice to meet you, {name}!"
print(welcome)
chat_file.write(f"User Name: {name}\n")
chat_file.write(welcome + "\n")

while True:

    print("\n========== MENU ==========")
    print("1. Say Hello")
    print("2. Tell Your Name")
    print("3. Show Current Time")
    print("4. Show Today's Date")
    print("5. Calculator")
    print("6. Tell a Joke")
    print("7. Motivation Quote")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        message = f"🤖 Hello, {name}! Have a nice day."
        print(message)
        chat_file.write(message + "\n")

    elif choice == "2":
        message = "🤖 My name is Python AI Chatbot."
        print(message)
        chat_file.write(message + "\n")

    elif choice == "3":
        current_time = datetime.now().strftime("%H:%M:%S")
        message = f"🤖 Current Time: {current_time}"
        print(message)
        chat_file.write(message + "\n")

    elif choice == "4":
        current_date = datetime.now().strftime("%d-%m-%Y")
        message = f"🤖 Today's Date: {current_date}"
        print(message)
        chat_file.write(message + "\n")

    elif choice == "5":
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+ - * /): ")
            num2 = float(input("Enter second number: "))

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "/":
                if num2 != 0:
                    result = num1 / num2
                else:
                    result = "Cannot divide by zero"
            else:
                result = "Invalid operator"

            message = f"🤖 Result: {result}"
            print(message)
            chat_file.write(message + "\n")

        except ValueError:
            print("🤖 Invalid Input")
            chat_file.write("Invalid Calculator Input\n")

    elif choice == "6":
        jokes = [
            "Why do programmers love Python? Because it's easy to read!",
            "Why did the computer get cold? It forgot to close its Windows!",
            "Debugging is like being a detective in a crime movie where you are also the criminal."
        ]

        joke = random.choice(jokes)
        print("😂", joke)
        chat_file.write("Joke: " + joke + "\n")

    elif choice == "7":
        quotes = [
            "Believe in yourself.",
            "Practice makes perfect.",
            "Every expert was once a beginner.",
            "Never stop learning.",
            "Success comes from consistency."
        ]

        quote = random.choice(quotes)
        print("💡", quote)
        chat_file.write("Quote: " + quote + "\n")

    elif choice == "8":
        goodbye = f"🤖 Goodbye, {name}! Have a great day."
        print(goodbye)
        chat_file.write(goodbye + "\n")
        chat_file.write("-" * 50 + "\n")
        chat_file.close()
        break

    else:
        print("❌ Invalid Choice")
        chat_file.write("Invalid Menu Choice\n")
        