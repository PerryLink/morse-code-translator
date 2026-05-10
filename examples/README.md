# 使用示例

## 基础 Python 调用

运行 `basic_usage.py` 查看基础使用示例:

```bash
cd examples
python basic_usage.py
```

## CLI 使用示例

### 1. 编码文本

```bash
# 完整命令
morse-code-translator encode "Hello World"

# 简写
morse-code-translator -e "SOS"
```

### 2. 解码摩尔斯码

```bash
# 完整命令
morse-code-translator decode ".... . .-.. .-.. ---"

# 简写
morse-code-translator -d "... --- ..."
```

### 3. 交互模式

```bash
morse-code-translator --interactive

# 或简写
morse-code-translator -i
```

在交互模式中:
- 输入 `e:文本` 进行编码
- 输入 `d:摩尔斯码` 进行解码
- 输入 `q` 退出

### 4. 输出到文件

```bash
morse-code-translator encode "Secret Message" -o output.txt
```

## 实际应用场景

### 场景 1: 群聊加密

```bash
$ morse-code-translator -e "Meet at 3pm tomorrow"
-- . . - / .- - / ...-- .--. -- / - --- -- --- .-. .-. --- .--
```

复制到群聊,只有懂摩尔斯码的朋友才能看懂!

### 场景 2: 学习摩尔斯码

使用交互模式练习:

```bash
$ morse-code-translator -i
> e:SOS
编码: ... --- ...
> d:... --- ...
解码: SOS
```

### 场景 3: 创意社交媒体内容

```bash
$ morse-code-translator -e "I Love Python"
.. / .-.. --- ...- . / .--. -.-- - .... --- -.
```

在社交媒体上发布,增加神秘感和趣味性!
