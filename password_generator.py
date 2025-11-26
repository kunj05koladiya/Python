"""Password Generator
Generates secure random passwords based on user preferences.
Ensures at least one uppercase letter, one digit, and one symbol (if chosen).
"""

import random
import string

def generate_password(length=8, use_upper=True, use_digits=True, use_symbols=True):
    if length < 4:
        raise ValueError("Length should be at least 4")
    
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    chars = lower
    if use_upper:
        chars += upper
    if use_digits:
        chars += digits
    if use_symbols:
        chars += symbols

    password_chars = []
    password_chars.append(random.choice(lower))  

    if use_upper:
        password_chars.append(random.choice(upper))

    if use_digits:
        password_chars.append(random.choice(digits))  

    if use_symbols:
        password_chars.append(random.choice(symbols))

    while len(password_chars) < length:
        password_chars.append(random.choice(chars))

    random.shuffle(password_chars)

    return "".join(password_chars)


def main():
    print("---- Password Generator ----")

    try:
        length = int(input("Password length (e.g. 8): "))
    except ValueError:
        print("Invalid number, using default 8.")
        length = 8

    up = input("Include uppercase? (y/n) [y]: ").strip().lower() != 'n'
    dg = input("Include digits? (y/n) [y]: ").strip().lower() != 'n'
    sy = input("Include symbols? (y/n) [y]: ").strip().lower() != 'n'

    try:
        pwd = generate_password(length, up, dg, sy)
        print("Generated password:", pwd)
    except Exception as e:
        print("Error:", e)

if __name__ == '__main__':
    main()
