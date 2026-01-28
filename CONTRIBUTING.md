# Contributing to morse-code-translator

[English](#english) | [中文](#中文)

---

## English

Thank you for your interest in morse-code-translator!

### Project Status

This is currently a **personal project** maintained by PerryLink ([@PerryLink](https://github.com/PerryLink)). While contributions are welcome, please note that this project is primarily developed and maintained by a single person.

### How to Report Issues

If you encounter any bugs or have feature requests, please:

1. **Check existing issues** first to avoid duplicates
2. **Create a new issue** with:
   - Clear and descriptive title
   - Detailed description of the problem or feature
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Environment information (OS, Python version, etc.)

### Development Environment Setup

#### Prerequisites

- Python 3.8.1 or higher
- Poetry (for dependency management)
- Git

#### Setup Steps

```bash
# 1. Fork and clone the repository
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# 2. Install Poetry (if not already installed)
curl -sSL https://install.python-poetry.org | python3 -

# 3. Install dependencies
poetry install

# 4. Activate virtual environment
poetry shell

# 5. Run tests to verify setup
poetry run pytest
```

### Code Standards

This project follows **PEP 8** style guidelines:

#### Formatting

- Use **Black** for code formatting:
  ```bash
  poetry run black src/
  ```

#### Linting

- Use **Flake8** for code linting:
  ```bash
  poetry run flake8 src/
  ```

#### Testing

- Write tests for new features
- Ensure all tests pass before submitting:
  ```bash
  poetry run pytest -v
  ```

#### Naming Conventions

- Functions and variables: `snake_case`
- Classes: `PascalCase`
- Constants: `UPPER_CASE`

#### Documentation

- Use Google-style docstrings:
  ```python
  def encode(text: str) -> str:
      """Convert text to Morse code.

      Args:
          text: The text to encode

      Returns:
          Morse code string
      """
      pass
  ```

### Pull Request Process

1. **Create a new branch** for your feature or bugfix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the code standards above

3. **Write or update tests** for your changes

4. **Run tests and linting**:
   ```bash
   poetry run pytest
   poetry run black src/
   poetry run flake8 src/
   ```

5. **Commit your changes** with clear commit messages:
   ```bash
   git add .
   git commit -m "Add: brief description of your changes"
   ```

6. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

7. **Create a Pull Request** on GitHub with:
   - Clear title describing the change
   - Detailed description of what and why
   - Reference to related issues (if any)
   - Screenshots or examples (if applicable)

### Commit Message Guidelines

Use clear and descriptive commit messages:

- `Add: new feature or file`
- `Update: modify existing feature`
- `Fix: bug fix`
- `Refactor: code refactoring`
- `Docs: documentation changes`
- `Test: add or update tests`

### Questions or Need Help?

- Open an issue for questions
- Email: novelnexusai@outlook.com
- GitHub: [@PerryLink](https://github.com/PerryLink)

---

## 中文

感谢你对 morse-code-translator 的关注!

### 项目状态

这是一个由 PerryLink ([@PerryLink](https://github.com/PerryLink)) 维护的**个人项目**。虽然欢迎贡献,但请注意这个项目主要由一个人开发和维护。

### 如何报告问题

如果你遇到任何 bug 或有功能建议,请:

1. **先检查现有 issues** 避免重复
2. **创建新 issue** 并包含:
   - 清晰描述性的标题
   - 问题或功能的详细描述
   - 复现步骤(针对 bug)
   - 预期行为 vs 实际行为
   - 环境信息(操作系统、Python 版本等)

### 开发环境搭建

#### 前置要求

- Python 3.8.1 或更高版本
- Poetry(用于依赖管理)
- Git

#### 搭建步骤

```bash
# 1. Fork 并克隆仓库
git clone https://github.com/PerryLink/morse-code-translator.git
cd morse-code-translator

# 2. 安装 Poetry(如果还没安装)
curl -sSL https://install.python-poetry.org | python3 -

# 3. 安装依赖
poetry install

# 4. 激活虚拟环境
poetry shell

# 5. 运行测试验证设置
poetry run pytest
```

### 代码规范

本项目遵循 **PEP 8** 风格指南:

#### 代码格式化

- 使用 **Black** 进行代码格式化:
  ```bash
  poetry run black src/
  ```

#### 代码检查

- 使用 **Flake8** 进行代码检查:
  ```bash
  poetry run flake8 src/
  ```

#### 测试

- 为新功能编写测试
- 提交前确保所有测试通过:
  ```bash
  poetry run pytest -v
  ```

#### 命名规范

- 函数和变量: `snake_case`
- 类: `PascalCase`
- 常量: `UPPER_CASE`

#### 文档

- 使用 Google 风格的文档字符串:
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

### Pull Request 流程

1. **创建新分支** 用于你的功能或 bug 修复:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **进行修改** 遵循上述代码规范

3. **编写或更新测试** 覆盖你的修改

4. **运行测试和检查**:
   ```bash
   poetry run pytest
   poetry run black src/
   poetry run flake8 src/
   ```

5. **提交修改** 使用清晰的提交信息:
   ```bash
   git add .
   git commit -m "Add: 简要描述你的修改"
   ```

6. **推送到你的 fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

7. **在 GitHub 上创建 Pull Request** 包含:
   - 描述修改的清晰标题
   - 详细说明修改了什么以及为什么
   - 引用相关 issues(如果有)
   - 截图或示例(如果适用)

### 提交信息指南

使用清晰描述性的提交信息:

- `Add: 新功能或文件`
- `Update: 修改现有功能`
- `Fix: bug 修复`
- `Refactor: 代码重构`
- `Docs: 文档修改`
- `Test: 添加或更新测试`

### 有问题或需要帮助?

- 提交 issue 询问问题
- 邮箱: novelnexusai@outlook.com
- GitHub: [@PerryLink](https://github.com/PerryLink)

---

## License | 许可证

By contributing to this project, you agree that your contributions will be licensed under the Apache License 2.0.

通过为本项目做出贡献,你同意你的贡献将在 Apache License 2.0 下授权。

Copyright 2026 PerryLink (novelnexusai@outlook.com)
