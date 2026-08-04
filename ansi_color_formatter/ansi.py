import re

ANSI_CODES = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "reset": "\033[0m"
}

def colorize(text: str, color: str) -> str:
    code = ANSI_CODES.get(color.lower(), "")
    return f"{code}{text}{ANSI_CODES['reset']}" if code else text

def strip_ansi(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)
