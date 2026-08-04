from ansi_color_formatter.formatter import colorize, strip_ansi
def test_ansi():
    c = colorize("hello", "red")
    assert strip_ansi(c) == "hello"
