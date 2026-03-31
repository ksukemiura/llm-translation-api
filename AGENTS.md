# AGENTS.md

## Project Overview

This repository is a minimal translation API built with FastAPI and the official OpenAI Python SDK.

- Entry point: `main.py`
- Supported languages enum: `language.py`
- Package manager / runner: `uv`
- Python version: `3.13+`

## Repository Map

- `main.py`: FastAPI app, request model, and `/translate` route
- `language.py`: `Language` enum with supported language labels
- `pyproject.toml`: project metadata and dependencies
- `uv.lock`: locked dependency graph