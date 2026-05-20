import random

# List of positive quotes
QUOTES = [
    "You are strong and amazing, keep smiling! ✨",
    "Don't forget you are achieving great things every day 💖",
    "Be kind to yourself today and always 🌸",
    "Success looks good on you, keep going girl! 🎀",
    "You look absolutely beautiful when you smile! 🥰"
]

# Function to get a random quote
def get_random_quote():
    return random.choice(QUOTES)