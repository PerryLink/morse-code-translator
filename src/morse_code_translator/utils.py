"""工具函数"""


def validate_morse_code(morse: str) -> bool:
    """验证摩尔斯电码格式是否正确

    Args:
        morse: 摩尔斯电码字符串

    Returns:
        是否为有效的摩尔斯电码
    """
    valid_chars = {".", "-", " ", "/"}
    return all(c in valid_chars for c in morse)


def format_output(text: str, max_width: int = 80) -> str:
    """格式化输出文本,支持自动换行

    Args:
        text: 要格式化的文本
        max_width: 最大宽度

    Returns:
        格式化后的文本
    """
    if len(text) <= max_width:
        return text

    lines = []
    current_line = ""

    for word in text.split():
        if len(current_line) + len(word) + 1 <= max_width:
            current_line += word + " "
        else:
            lines.append(current_line.strip())
            current_line = word + " "

    if current_line:
        lines.append(current_line.strip())

    return "\n".join(lines)
