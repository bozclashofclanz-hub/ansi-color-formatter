import argparse
from .formatter import colorize, strip_ansi

def main():
    s = colorize("SUCCESS", "green")
    print("Formatted:", s)
    print("Stripped:", strip_ansi(s))
if __name__ == "__main__":
    main()
