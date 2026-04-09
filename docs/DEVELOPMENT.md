# 开发文档

## 项目结构

```
morse-code-translator/
├── .github/workflows/    # CI/CD 配置
├── src/                  # 源代码
│   └── morse_code_translator/
│       ├── __init__.py   # 包初始化
│       ├── __main__.py   # 入口点
│       ├── cli.py        # CLI 接口
│       └── core.py       # 核心逻辑
├── tests/                # 测试文件
├── examples/             # 使用示例
├── docs/                 # 文档
└── pyproject.toml        # 项目配置
```

## 开发环境设置

### 1. 安装 Poetry

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### 2. 克隆项目

```bash
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator
```

### 3. 安装依赖

```bash
poetry install
```

### 4. 激活虚拟环境

```bash
poetry shell
```

## 开发工作流

### 运行测试

```bash
# 运行所有测试
poetry run pytest

# 运行特定测试文件
poetry run pytest tests/test_core.py

# 显示详细输出
poetry run pytest -v

# 显示测试覆盖率
poetry run pytest --cov=morse_code_translator
```

### 代码格式化

```bash
# 格式化代码
poetry run black src/

# 检查格式
poetry run black --check src/
```

### 代码检查

```bash
# 运行 Flake8
poetry run flake8 src/
```

### 本地运行

```bash
# 作为模块运行
poetry run python -m morse_code_translator encode "Hello"

# 运行示例
poetry run python examples/basic_usage.py
```

## 添加新功能

### 1. 创建新分支

```bash
git checkout -b feature/your-feature-name
```

### 2. 编写代码

在 `src/morse_code_translator/` 中添加你的代码。

### 3. 编写测试

在 `tests/` 中添加对应的测试文件。

### 4. 运行测试

```bash
poetry run pytest
```

### 5. 提交代码

```bash
git add .
git commit -m "Add your feature"
git push origin feature/your-feature-name
```

### 6. 创建 Pull Request

在 GitHub 上创建 Pull Request。

## 发布新版本

### 1. 更新版本号

编辑 `pyproject.toml` 和 `src/morse_code_translator/__init__.py` 中的版本号。

### 2. 更新 CHANGELOG

在 `CHANGELOG.md` 中记录变更。

### 3. 构建包

```bash
poetry build
```

### 4. 发布到 PyPI

```bash
poetry publish
```

## 代码规范

### Python 风格

- 遵循 PEP 8 规范
- 使用 Black 进行代码格式化
- 行长度限制为 88 字符

### 命名规范

- 函数和变量: `snake_case`
- 类: `PascalCase`
- 常量: `UPPER_CASE`

### 文档字符串

使用 Google 风格的文档字符串:

```python
def encode(text: str) -> str:
    """将文本转换为摩尔斯电码

    Args:
        text: 要编码的文本

    Returns:
        摩尔斯电码字符串
    """
    pass
```

## 调试技巧

### 使用 Rich 的 print

```python
from rich import print
print(f"[green]调试信息[/green]: {variable}")
```

### 使用 pdb

```python
import pdb; pdb.set_trace()
```

### 查看详细错误

```bash
poetry run python -m morse_code_translator encode "test" --verbose
```

## 常见问题

### Q: 如何添加新的字符支持?

A: 在 `core.py` 的 `MORSE_CODE_DICT` 中添加新的映射。

### Q: 如何修改 CLI 参数?

A: 编辑 `cli.py` 中的 Click 装饰器。

### Q: 测试失败怎么办?

A: 运行 `poetry run pytest -v` 查看详细错误信息。

## 资源链接

- [Poetry 文档](https://python-poetry.org/docs/)
- [Click 文档](https://click.palletsprojects.com/)
- [Rich 文档](https://rich.readthedocs.io/)
- [Pytest 文档](https://docs.pytest.org/)
