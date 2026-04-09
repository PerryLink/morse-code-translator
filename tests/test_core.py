"""核心功能测试"""

import pytest
from morse_code_translator import core


def test_encode_simple():
    assert core.encode("SOS") == "... --- ..."


def test_encode_phrase():
    result = core.encode("I Love Python")
    assert ".. / .-.. --- ...- . / .--. -.-- - .... --- -." == result


def test_decode_simple():
    assert core.decode("... --- ...") == "SOS"


def test_decode_phrase():
    morse = ".... . .-.. .-.. ---"
    assert core.decode(morse) == "HELLO"


def test_encode_with_numbers():
    assert core.encode("123") == ".---- ..--- ...--"


def test_decode_with_numbers():
    assert core.decode(".---- ..--- ...--") == "123"


def test_encode_lowercase():
    assert core.encode("hello") == ".... . .-.. .-.. ---"


def test_decode_invalid_morse():
    result = core.decode(".... xxxxx .-.. .-.. ---")
    assert "?" in result
