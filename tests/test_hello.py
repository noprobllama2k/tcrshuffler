import pytest
from tcrshuffler.hello import say_hello

def test_say_hello():
    assert say_hello("World") == "Hello, World!"
    assert say_hello("TCR") == "Hello, TCR!"

def test_bonjour_monde():
    from tcrshuffler.hello import bonjour_monde
    assert bonjour_monde() == "Bonjour, le monde !"
