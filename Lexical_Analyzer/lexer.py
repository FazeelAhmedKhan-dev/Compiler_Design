"""
Lexer for custom language [OUROBOROS]
"""

keywords = {"func": "TOKEN_FUNC", 
            "show": "TOKEN_PRINT", 
            "restore": "TOKEN_RETURN"}

operators = {"+": "TOKEN_ADD", 
             "-": "TOKEN_SUBTRACT",
             "*": "TOKEN_MULTIPLY",
             "/": "TOKEN_DIVIDE"}

symbols = {"{": "TOKEN_OPEN_B", 
           "}": "TOKEN_CLOSE_B",
           "=": "TOKEN_ASSIGN",
           "(": "TOKEN_OPEN_P",
           ")": "TOKEN_CLOSED_P",
           ";": "TOKEN_TERMINATE"}


file_path = "main.ob"

with open(file_path, "r") as file:
    source_code = file.read()

i = 0

tokens = []
print(source_code)

while i < len(source_code):

    container = []

    if source_code[i].isspace():
        i += 1
        continue

    if 97 <= ord(source_code[i]) <= 122:

        while i < len(source_code):
            
            if 122 < ord(source_code[i]) or ord(source_code[i]) < 97:
                word = "".join(container)

                if word in keywords:
                    tokens.append(keywords[word])
                else:
                    tokens.append("TOKEN_IDENTIFIER")
                 
                break

            container.append(source_code[i])
            i += 1

    elif 48 <= ord(source_code[i]) <= 57:

        while i < len(source_code):
            
            if 57 < ord(source_code[i]) or ord(source_code[i]) < 48:
                nums = "".join(container)
                tokens.append("TOKEN_INT")
                break

            container.append(source_code[i])
            i += 1

    
    elif source_code[i] in operators:
        tokens.append(operators[source_code[i]])
        i += 1

    elif source_code[i] in symbols:
        tokens.append(symbols[source_code[i]])
        i += 1
    
    else:
        i += 1

print(" ".join(tokens))