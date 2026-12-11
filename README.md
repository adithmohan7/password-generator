# Password Generator

A simple command-line program that generates a random password
of a length you choose, using letters, digits, and optionally symbols.

## Features
- Choose the password length
- Choose whether to include symbols
- Guarantees at least one character from each selected type
- Shuffles characters so the structure is not predictable

## Requirements
- Python 3.x
- No extra libraries (uses the built-in `random` and `string` modules)

## How to run
```bash
python password_generator.py
```

## Example
```
Password length (min 4): 12
Include symbols? (yes/no): yes
Your password: k#8Tq!wZ2mP_
```

## How it works
1. Builds a list of character groups (letters, digits, and symbols if chosen).
2. Picks one random character from each group.
3. Fills the remaining length from all groups combined.
4. Shuffles the characters and joins them into one string.

## Note
This uses `random`, which is fine for learning but not cryptographically
secure. For real passwords, use the `secrets` module.

## Author
Adith