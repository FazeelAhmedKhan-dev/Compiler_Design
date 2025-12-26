# 🐍 OUROBOROS Lexer

This project implements a **Lexical Analyzer (Lexer)** for a custom programming language called **OUROBOROS**.  
The lexer is the **first phase of a compiler**, responsible for converting raw source code into meaningful tokens.

## ✨ Features
- 🔑 Identifies **keywords** (e.g., `func`, `show`, `restore`)
- 🆔 Detects **identifiers** (variable and function names)
- 🔢 Recognizes **integer constants**
- ➕ Parses **operators** (`+`, `-`, `*`, `/`)
- 🧱 Handles **symbols and delimiters** (`{ } ( ) = ;`)
- ⛔ Ignores **whitespace and new lines**

## ⚙️ How It Works
- Reads source code from a file (`main.ob`)
- Scans the code **character by character**
- Groups characters into valid tokens
- Outputs a sequential list of token types

This project demonstrates the core concepts of **lexical analysis** and forms the foundation for building a complete compiler or interpreter in the future.
