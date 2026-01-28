# 🚀 快速开始指南

## 安装步骤

### 方法 1: 使用 Poetry (推荐)

```bash
# 1. 克隆项目
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# 2. 安装 Poetry (如果还没安装)
curl -sSL https://install.python-poetry.org | python3 -

# 3. 安装依赖
poetry install

# 4. 运行测试
poetry run pytest

# 5. 开始使用
poetry run morse-code-translator encode "Hello World"
```

### 方法 2: 使用 pip

```bash
# 1. 克隆项目
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# 2. 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. 安装项目
pip install -e .

# 4. 开始使用
morse-code-translator encode "Hello World"
```

## 基础使用

### 1. 编码文本

```bash
# 完整命令
morse-code-translator encode "I Love Python"
# 输出: .. / .-.. --- ...- . / .--. -.-- - .... --- -.

# 简写
morse-code-translator -e "SOS"
# 输出: ... --- ...
```

### 2. 解码摩尔斯码

```bash
# 完整命令
morse-code-translator decode ".... . .-.. .-.. ---"
# 输出: HELLO

# 简写
morse-code-translator -d "... --- ..."
# 输出: SOS
```

### 3. 交互模式

```bash
morse-code-translator --interactive
# 或
morse-code-translator -i
```

在交互模式中:
- 输入 `e:你的文本` 进行编码
- 输入 `d:摩尔斯码` 进行解码
- 输入 `q` 退出

示例:
```
> e:Hello
编码: .... . .-.. .-.. ---
> d:.... . .-.. .-.. ---
解码: HELLO
> q
再见!
```

### 4. 保存到文件

```bash
morse-code-translator encode "Secret Message" -o output.txt
```

## Python 模块调用

```python
from morse_code_translator import core

# 编码
morse = core.encode("Hello World")
print(morse)  # .... . .-.. .-.. --- / .-- --- .-. .-.. -..

# 解码
text = core.decode("... --- ...")
print(text)  # SOS
```

## 常见问题

### Q: 如何查看帮助信息?
```bash
morse-code-translator --help
```

### Q: 支持哪些字符?
支持:
- 字母 A-Z (自动转大写)
- 数字 0-9
- 常用标点符号: . , ? ' ! / ( ) & : ; = + - _ " $ @

### Q: 如何运行测试?
```bash
poetry run pytest
# 或
make test
```

### Q: 如何格式化代码?
```bash
poetry run black src/
# 或
make format
```

## 实用技巧

### 技巧 1: 群聊加密
```bash
$ morse-code-translator -e "Meet at 3pm"
-- . . - / .- - / ...-- .--. --
```
复制到群聊,只有懂摩尔斯码的人才能看懂!

### 技巧 2: 管道操作
```bash
echo "Hello" | xargs morse-code-translator encode
```

### 技巧 3: 批量处理
```bash
# 创建一个包含多行文本的文件
cat > messages.txt << EOF
Hello
World
Python
EOF

# 批量编码
while read line; do
  morse-code-translator encode "$line"
done < messages.txt
```

## 下一步

- 查看 [README.md](README.md) 了解更多功能
- 查看 [examples/](examples/) 目录查看更多示例
- 查看 [docs/MORSE_CODE_REFERENCE.md](docs/MORSE_CODE_REFERENCE.md) 学习摩尔斯电码
- 查看 [CONTRIBUTING.md](CONTRIBUTING.md) 了解如何贡献代码

## 获取帮助

- 提交 Issue: https://github.com/PerryLink/morse-code-translator/issues
- 查看文档: [docs/](docs/)
- 运行示例: `python examples/basic_usage.py`

祝你使用愉快! 🎉
