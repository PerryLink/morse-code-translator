"""核心翻译逻辑"""

MORSE_CODE_DICT = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
    ".": ".-.-.-",
    ",": "--..--",
    "?": "..--..",
    "'": ".----.",
    "!": "-.-.--",
    "/": "-..-.",
    "(": "-.--.",
    ")": "-.--.-",
    "&": ".-...",
    ":": "---...",
    ";": "-.-.-.",
    "=": "-...-",
    "+": ".-.-.",
    "-": "-....-",
    "_": "..--.-",
    '"': ".-..-.",
    "$": "...-..-",
    "@": ".--.-.",
}

REVERSE_MORSE_DICT = {v: k for k, v in MORSE_CODE_DICT.items()}


def encode(text: str) -> str:
    """将文本转换为摩尔斯电码"""
    words = text.upper().split()
    encoded_words = []

    for word in words:
        encoded_chars = []
        for char in word:
            if char in MORSE_CODE_DICT:
                encoded_chars.append(MORSE_CODE_DICT[char])
        if encoded_chars:
            encoded_words.append(" ".join(encoded_chars))

    return " / ".join(encoded_words)


def decode(morse: str) -> str:
    """将摩尔斯电码转换为文本"""
    words = morse.split(" / ")
    decoded_words = []

    for word in words:
        chars = word.split()
        decoded_chars = []
        for char in chars:
            if char in REVERSE_MORSE_DICT:
                decoded_chars.append(REVERSE_MORSE_DICT[char])
            else:
                decoded_chars.append("?")
        if decoded_chars:
            decoded_words.append("".join(decoded_chars))

    return " ".join(decoded_words)
