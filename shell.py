from lexer import Lexer
from parse import Parser
from interpreter import Interpreter
from data import Data
 
base = Data()
 
while True:
    try:
        text = input("OpLanguage: ")
    except (KeyboardInterrupt, EOFError):
        print("\nBye!")
        break
 
    if not text.strip():
        continue
 
    if text.strip() == "exit":
        break
 
    try:
        tokens = Lexer(text).tokenize()
        tree = Parser(tokens).parse()
        result = Interpreter(tree, base).interpret()
        if result is not None:
            print(result)
    except Exception as error:
        print(f"Error: {type(error).__name__}: {error}")
 