# OpLanguage

A small interpreted programming language written in Python, with no external libraries. It was built to learn how lexers, parsers and interpreters work.

## Features

- Integer and decimal arithmetic (`+ - * /`) with operator precedence and brackets
- Unary `+` and `-`
- Variables with `make`
- Comparisons: `>`, `<`, `>=`, `<=`, `?=` (equals)
- Logic: `and`, `or`, `not` (true is `1`, false is `0`)
- `if` / `elif` / `else`
- `while` loops
- Error messages that keep the shell running

## Run

Requires Python 3.

```bash
python shell.py
```

Type `exit` or press Ctrl+C to quit.

## Example

```
OpLanguage: 2 + 3 * 4
14
OpLanguage: make a = 5
{'a': 5}
OpLanguage: a + 1
6
OpLanguage: if a > 3 do make b = 10
{'a': 5, 'b': 10}
OpLanguage: while a < 7 do make a = a + 1
{'a': 6, 'b': 10}
{'a': 7, 'b': 10}
```

## How it works

```
source code -> Lexer -> tokens -> Parser -> syntax tree -> Interpreter -> result
```

| File | Role |
|---|---|
| `shell.py` | Interactive prompt that runs each line |
| `lexer.py` | Splits text into tokens |
| `parse.py` | Builds a syntax tree using recursive descent |
| `interpreter.py` | Evaluates the tree |
| `data.py` | Stores variables |
| `tokens.py` | Token classes |

## Current limitations

- No strings, functions or comments
- One statement per line
- Variable names can contain letters only

## Credits

Built by following a video course on creating a programming language in Python, with additional fixes to parsing, type handling and error reporting.