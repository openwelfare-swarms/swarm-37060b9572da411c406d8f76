"""Shouting helper."""


def shout(text):
    """Return text in upper case with an exclamation mark.

    >>> shout("hello")
    'HELLO!'
    >>> shout("")
    '!'
    """
    return text.upper() + "!"
