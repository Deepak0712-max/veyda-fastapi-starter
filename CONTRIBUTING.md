# Contributing to VEYDA FastAPI Starter Kit

Thank you for your interest in contributing to VEYDA FastAPI Starter Kit!

We welcome bug reports, documentation improvements, feature suggestions, and code contributions.

## Getting Started

1. Fork the repository on GitHub.
2. Clone your fork to your computer.
3. Create a new branch for your contribution.
4. Make your changes and test them locally.
5. Commit your changes with a clear commit message.
6. Open a pull request describing your changes.

## Development Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m uvicorn app.main:app --reload --port 8001
```

API documentation is available at:

http://127.0.0.1:8001/docs

## Contribution Guidelines

- Keep changes focused and clearly documented.
- Follow Python coding conventions.
- Do not include passwords, API keys, private databases, or confidential information.
- Add or update tests when changing application behavior, once the test suite is available.
- Update documentation when adding new functionality.
- Be respectful when discussing issues and reviewing contributions.

## Reporting Bugs

When opening a bug report, include:

- A description of the problem
- Steps to reproduce it
- Expected behavior
- Actual behavior
- Relevant error messages with secrets removed

## Suggesting Features

Open a GitHub issue describing the proposed feature, why it is useful, and how it could work.

For major changes, please discuss the proposal in an issue before starting development.

## Pull Requests

Before submitting a pull request:

- Ensure your changes work locally.
- Explain what your pull request changes.
- Link any related GitHub issues.
- Keep unrelated changes in separate pull requests.

## License

By contributing, you agree that your contributions will be licensed under the project's MIT License.