.PHONY: install test lint format clean run help

help:
	@echo "可用命令:"
	@echo "  make install  - 安装项目依赖"
	@echo "  make test     - 运行测试"
	@echo "  make lint     - 代码检查"
	@echo "  make format   - 代码格式化"
	@echo "  make clean    - 清理临时文件"
	@echo "  make run      - 运行示例"

install:
	poetry install

test:
	poetry run pytest -v

lint:
	poetry run flake8 src/
	poetry run black --check src/

format:
	poetry run black src/

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf dist/ build/ .pytest_cache/

run:
	poetry run python examples/basic_usage.py
