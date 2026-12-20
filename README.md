# Rule-Based Chatbot

Project 1 of my DecodeLabs Artificial Intelligence internship (Batch 2026).

A simple chatbot in Python that replies to fixed questions using a dictionary and if-else statements. It does not use machine learning.

## How to run

1. Install Python 3
2. Download `chatbot.py`
3. Run it in a terminal:

```
python chatbot.py
```

## What it does

- Runs in a `while True` loop until the user types `bye`, `exit` or `quit`
- Cleans the input (lowercase, removes extra spaces and ? ! .)
- Looks up the answer in a dictionary of 11 questions
- Gives a default reply if it does not know the question
- Asks a follow-up question when you type `how are you`

## Example

```
Decode Bot: Hello! Type 'help' to see what I know or 'bye' to exit.
You:   HELLO
Decode Bot: Hi there! How can I help you?
You: What is AI?
Decode Bot: AI means making computers do things that normally need human intelligence.
You: pizza
Decode Bot: Sorry, I do not understand. Type 'help'.
You: bye
Decode Bot: Bye! See you soon.
```

## How it works

Input -> Process -> Output. The bot reads and cleans the text, checks it against the rules, and prints a reply.

## Limitations

It only understands exact phrases, so "hello there" will not match. A future version could use NLP to understand similar sentences.
