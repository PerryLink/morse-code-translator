# 📡 Morse Code Translator

[![Python Version](https://img.shields.io/badge/python-3.8.1%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)](LICENSE)
[![Poetry](https://img.shields.io/badge/poetry-managed-blue.svg)](https://python-poetry.org/)

> A secret communication tool - Encode and decode messages using Morse code

> 秘密通信工具 - 使用摩尔斯电码编码和解码消息

Send mysterious Morse code messages in group chats and make your messages look as cool as a hacker!

在群聊中发送神秘的摩尔斯电码,让你的消息看起来像黑客一样酷!

---

## ✨ Features | 核心特性

- 🔐 **Bidirectional Conversion** - Text ↔ Morse code translation | 文本 ↔ 摩尔斯电码双向转换
- 🎨 **Beautiful Terminal Output** - Enhanced with Rich library | 美观的终端输出(基于 Rich 库)
- 💻 **Simple CLI Interface** - Easy to use command-line tool | 简洁的 CLI 接口
- 📝 **Interactive Mode** - Real-time encoding/decoding | 支持交互模式
- 💾 **File Output** - Save results to files | 支持输出到文件
- 🔤 **Comprehensive Support** - Letters, numbers, and common punctuation | 支持字母、数字和常用标点符号

---

## 🚀 Quick Start | 快速开始

### Installation | 安装

**Using Poetry (Recommended) | 使用 Poetry(推荐)**

```bash
# Clone the repository | 克隆仓库
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# Install Poetry if not already installed | 安装 Poetry(如果还没安装)
curl -sSL https://install.python-poetry.org | python3 -

# Install dependencies | 安装依赖
poetry install

# Run tests | 运行测试
poetry run pytest
```

**Using pip | 使用 pip**

```bash
# Clone the repository | 克隆仓库
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# Create virtual environment | 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install the project | 安装项目
pip install -e .
```

---

## 📖 Usage Guide | 使用指南

### Basic Commands | 基础命令

**Encode Text | 编码文本**

```bash
# Full command | 完整命令
morse-code-translator encode "I Love Python"
# Output: .. / .-.. --- ...- . / .--. -.-- - .... --- -.

# Shorthand | 简写
morse-code-translator -e "SOS"
# Output: ... --- ...
```

**Decode Morse Code | 解码摩尔斯电码**

```bash
# Full command | 完整命令
morse-code-translator decode ".... . .-.. .-.. ---"
# Output: HELLO

# Shorthand | 简写
morse-code-translator -d "... --- ..."
# Output: SOS
```

**Interactive Mode | 交互模式**

```bash
morse-code-translator --interactive
# or | 或
morse-code-translator -i
```

In interactive mode | 在交互模式中:
- Type `e:your text` to encode | 输入 `e:你的文本` 进行编码
- Type `d:morse code` to decode | 输入 `d:摩尔斯码` 进行解码
- Type `q` to quit | 输入 `q` 退出

**Save to File | 保存到文件**

```bash
morse-code-translator encode "Secret Message" -o output.txt
```

### Python Module Usage | Python 模块调用

```python
from morse_code_translator import core

# Encode | 编码
morse = core.encode("Hello World")
print(morse)  # .... . .-.. .-.. --- / .-- --- .-. .-.. -..

# Decode | 解码
text = core.decode("... --- ...")
print(text)  # SOS
```

### Use Cases | 应用场景

**1. Encrypted Group Chat Communication | 群聊加密通信**

```bash
$ morse-code-translator -e "Meet at 3pm"
-- . . - / .- - / ...-- .--. --
```

Copy to group chat - only those who understand Morse code can read it!

复制到群聊,只有懂摩尔斯电码的人才能看懂!

**2. Learning Morse Code | 学习摩尔斯电码**

Use interactive mode to practice encoding and decoding.

使用交互模式练习编码和解码。

**3. Creative Social Media Content | 创意社交媒体内容**

Post Morse code on social media to add mystery and fun!

在社交媒体上发布摩尔斯电码,增加神秘感和趣味性!

---

## 📁 Project Structure | 项目结构

```
morse-code-translator/
├── .github/workflows/      # CI/CD configuration | CI/CD 配置
├── docs/                   # Documentation | 文档
├── examples/               # Usage examples | 使用示例
├── src/                    # Source code | 源代码
│   └── morse_code_translator/
│       ├── __init__.py     # Package initialization | 包初始化
│       ├── __main__.py     # Entry point | 入口点
│       ├── cli.py          # CLI interface | CLI 接口
│       ├── core.py         # Core logic | 核心逻辑
│       └── utils.py        # Utility functions | 工具函数
├── tests/                  # Test files | 测试文件
├── LICENSE                 # Apache 2.0 License | Apache 2.0 许可证
├── README.md               # Project documentation | 项目说明
├── pyproject.toml          # Poetry configuration | Poetry 配置
└── CONTRIBUTING.md         # Contribution guide | 贡献指南
```

---

## 🛠️ Tech Stack | 技术栈

### Core Dependencies | 核心依赖

- **Python** ^3.8.1 - Programming language | 编程语言
- **Click** ^8.1.0 - CLI framework | CLI 框架
- **Rich** ^13.0.0 - Terminal beautification | 终端美化

### Development Dependencies | 开发依赖

- **Pytest** ^7.0.0 - Testing framework | 测试框架
- **Black** ^23.0.0 - Code formatter | 代码格式化
- **Flake8** ^6.0.0 - Code linter | 代码检查

---

## 🔤 Supported Characters | 支持的字符

- **Letters | 字母**: A-Z (automatically converted to uppercase | 自动转大写)
- **Numbers | 数字**: 0-9
- **Punctuation | 标点**: . , ? ' ! / ( ) & : ; = + - _ " $ @

---

## 📋 Morse Code Rules | 摩尔斯电码规则

- Letters are separated by **spaces** | 字母之间用**空格**分隔
- Words are separated by **` / `** | 单词之间用 **` / `** 分隔
- `.` represents a short signal (dot) | `.` 表示短信号(点)
- `-` represents a long signal (dash) | `-` 表示长信号(划)

---

## 🧪 Development | 开发

```bash
# Run tests | 运行测试
poetry run pytest

# Code formatting | 代码格式化
poetry run black src/

# Code linting | 代码检查
poetry run flake8 src/

# Run example | 运行示例
poetry run python examples/basic_usage.py
```

---

## 🤝 Contributing | 贡献

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details.

欢迎贡献!请阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 了解详情。

---

## 📄 License | 许可证

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.

本项目采用 Apache License 2.0 许可证 - 详见 [LICENSE](LICENSE) 文件。

Copyright 2026 PerryLink (novelnexusai@outlook.com)

---

## 📞 Contact | 联系方式

- **GitHub**: [@PerryLink](https://github.com/PerryLink)
- **Email**: novelnexusai@outlook.com
- **Project**: [morse-code-translator](https://github.com/PerryLink/morse-code-translator)

---

## 🌟 Acknowledgments | 致谢

- Developed with [Claude Code](https://claude.com/claude-code)
- Inspired by the classic Morse code communication system
- 使用 [Claude Code](https://claude.com/claude-code) 开发
- 灵感来自经典的摩尔斯电码通信系统

---

**If this project helps you, please give it a ⭐️!**

**如果这个项目对你有帮助,请给个 ⭐️!**
