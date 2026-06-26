#!/usr/bin/env python3
"""
Project 1 - Rule-Based AI Chatbot

A simple chatbot that uses a Python dictionary to reply to
predefined user inputs.
"""

import sys

# Terminal colors
COLOR_HEADER = "\033[95m"
COLOR_BOT = "\033[94m"
COLOR_USER = "\033[92m"
COLOR_GRAY = "\033[90m"
COLOR_RESET = "\033[0m"

# Chatbot responses
KNOWLEDGE_BASE = {
    "hello": "Hello! How can I help you today?",
    "hi": "Hi! Nice to meet you.",
    "hey": "Hey! What's up?",

    "about": (
        "This is a simple rule-based chatbot built using Python.\n"
        "It replies to predefined commands stored in a dictionary."
    ),

    "help": (
        "You can try these commands:\n"
        "  - hello / hi / hey\n"
        "  - about\n"
        "  - skills\n"
        "  - contact\n"
        "  - help\n"
        "  - exit"
    ),

    "skills": (
        "I can:\n"
        "- Reply to predefined commands\n"
        "- Use a Python dictionary for fast lookups\n"
        "- Handle unknown inputs with a default response"
    ),

    "contact": (
        "You can contact DecodeLabs through their training portal "
        "or by email at support@decodelabs.ai."
    ),
}

# Commands to close the chatbot
EXIT_COMMANDS = {"exit", "bye", "quit", "goodbye"}

# Default reply
FALLBACK_RESPONSE = (
    "Sorry, I don't understand that. "
    "Type 'help' to see the available commands."
)


def sanitize_input(user_input: str) -> str:
    """Clean the user's input."""
    return user_input.strip().lower()


def print_header():
    """Display the chatbot header."""
    border = "=" * 55

    print(f"{COLOR_HEADER}{border}")
    print("               RULE-BASED AI CHATBOT")
    print(border + COLOR_RESET)
    print(
        f"{COLOR_GRAY}Type 'help' to see available commands."
        f"\nType 'exit' to quit.{COLOR_RESET}\n"
    )


def main():
    # Show welcome message
    print_header()

    # Main loop
    while True:
        try:
            raw_input = input(f"{COLOR_USER}You: {COLOR_RESET}")

            # Clean the input
            user_input = sanitize_input(raw_input)

            if not user_input:
                continue

            # Exit if requested
            if user_input in EXIT_COMMANDS:
                print(f"\n{COLOR_BOT}Chatbot:{COLOR_RESET} Goodbye! Have a nice day.")
                break

            # Get chatbot reply
            response = KNOWLEDGE_BASE.get(user_input, FALLBACK_RESPONSE)

            print(f"{COLOR_BOT}Chatbot:{COLOR_RESET} {response}\n")

        except (KeyboardInterrupt, EOFError):
            print(f"\n\n{COLOR_BOT}Chatbot:{COLOR_RESET} Goodbye!")
            sys.exit(0)


if __name__ == "__main__":
    main()