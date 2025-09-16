@echo off
uv sync --prerelease=allow
uv tool install pre-commit
uvx pre-commit install