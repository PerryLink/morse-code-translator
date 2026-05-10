"""基础使用示例"""

from morse_code_translator import core

# 示例 1: 编码文本
text = "Hello World"
encoded = core.encode(text)
print(f"原文: {text}")
print(f"摩尔斯码: {encoded}")
print()

# 示例 2: 解码摩尔斯码
morse = "... --- ..."
decoded = core.decode(morse)
print(f"摩尔斯码: {morse}")
print(f"解码: {decoded}")
print()

# 示例 3: 编码带数字的文本
text_with_numbers = "Python 3.11"
encoded_numbers = core.encode(text_with_numbers)
print(f"原文: {text_with_numbers}")
print(f"摩尔斯码: {encoded_numbers}")
print()

# 示例 4: 秘密消息
secret = "I Love Python"
secret_morse = core.encode(secret)
print(f"秘密消息: {secret}")
print(f"加密后: {secret_morse}")
print(f"解密后: {core.decode(secret_morse)}")
