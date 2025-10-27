# hello_ai.py
# Logan Kalenze
# CSCI 130 - Week 1 Project
# 10/26/2025

import random
import datetime

def greeting_agent():
    """
    A simple AI agent that provides personalized greetings.
    This demonstrates a simple reflex agent from Chapter 2.
    """

    # Get current time
    current_hour = datetime.datetime.now().hour

    # Determine time of day
    if current_hour < 12:
        time_period = "morning"
    elif current_hour < 17:
        time_period = "afternoon"
    else:
        time_period = "evening"

    # Get user's name
    name = input("What is your name? ")

    # Generate personalized greeting
    greetings = [
        f"Good {time_period}, {name}! Welcome to AI class!",
        f"Hello {name}! Hope you're having a great {time_period}!",
        f"Hi {name}! Ready to learn AI this {time_period}?",
        f"Hey {name}, Logan’s AI greeter says hello from the code world!",
    ]

    # Select and display random greeting
    print(random.choice(greetings))

    # Simple conversation
    mood = input("\nHow are you feeling about learning AI? ")

    # Simple response based on keywords (reflex agent behavior)
    if "excited" in mood.lower() or "good" in mood.lower():
        print("That's wonderful! Your enthusiasm will help you learn!")
    elif "nervous" in mood.lower() or "worried" in mood.lower():
        print("Don't worry! We'll take it step by step.")
    elif "tired" in mood.lower() or "sleepy" in mood.lower():
        print("You’ve got this! Maybe a short break will help you refocus.")
    else:
        print(f"Thanks for sharing, {name}! Let's make this a great learning experience!")

    # Display an AI fact
    ai_facts = [
        "Did you know? The term 'Artificial Intelligence' was coined in 1956!",
        "Fun fact: Your smartphone uses AI for face recognition!",
        "AI insight: Netflix uses AI to recommend shows you might like!",
        "Did you know? AI helps doctors detect diseases earlier!",
        "AI is used in video games to make NPCs act smarter and adapt to players!",
        "AI is helping scientists design new materials and medicines faster than ever!",
    ]

    print(f"\n{random.choice(ai_facts)}")
    print("\nLet's start our AI journey together!")


# Run the program
if __name__ == "__main__":
    print("=" * 50)
    print("Welcome to CSCI 130: Introduction to AI")
    print("=" * 50)
    print()
    greeting_agent()
