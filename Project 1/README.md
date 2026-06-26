# Rule-Based AI Chatbot

This is a simple rule-based chatbot built in Python. It responds to a small set of predefined commands using a Python dictionary. The project demonstrates basic programming concepts such as loops, dictionaries, functions, and user input handling.

---

## Features

- Responds to predefined commands
- Uses a Python dictionary to store responses
- Ignores uppercase and lowercase differences
- Handles unknown commands with a default message
- Lets the user exit the program using simple commands
- Uses colored text to make the terminal output easier to read

---

## How It Works

The chatbot keeps running until the user chooses to exit.

1. The user enters a message.
2. The input is converted to lowercase and extra spaces are removed.
3. The program checks if the input exists in the dictionary.
4. If a match is found, the corresponding response is displayed.
5. If there is no match, the chatbot displays a default message.
6. The program continues until the user types `exit`, `bye`, `quit`, or `goodbye`.

---

## Commands

The chatbot understands the following commands:

- `hello`
- `hi`
- `hey`
- `about`
- `help`
- `skills`
- `contact`

To close the chatbot, type:

- `exit`
- `bye`
- `quit`
- `goodbye`

---

## Running the Program

Make sure Python is installed on your computer.

Open a terminal in the project folder and run:

```bash
python chatbot.py
```

---

## Example Output

```text
=======================================================
               RULE-BASED AI CHATBOT
=======================================================
Type 'help' to see available commands.
Type 'exit' to quit.

You: hello
Chatbot: Hello! How can I help you today?

You: about
Chatbot: This is a simple rule-based chatbot built using Python.
It replies to predefined commands stored in a dictionary.

You: exit
Chatbot: Goodbye! Have a nice day.
```

---

## Concepts Used

- Python dictionaries
- Functions
- While loop
- If statements
- User input
- String methods (`lower()` and `strip()`)
- Dictionary `.get()` method

---

## Future Improvements

Some ideas for improving this chatbot include:

- Add more commands and responses
- Match similar words instead of exact commands
- Save chat history
- Create a graphical user interface (GUI)
- Connect it to an AI model for more natural conversations

---

## Author

Created as a practice project to learn the basics of Python programming and simple chatbot development.