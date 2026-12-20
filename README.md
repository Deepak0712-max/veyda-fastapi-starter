# VEYDA FastAPI Starter Kit

An open-source Python backend starter kit built with FastAPI.

## Overview

VEYDA FastAPI Starter Kit is a beginner-friendly project designed to help developers learn how to build REST APIs using Python and FastAPI.

The project provides a foundation for building modular, maintainable backend applications.

## Current Features

- FastAPI application setup
- Interactive Swagger API documentation
- Health-check endpoint
- System information endpoint
- Automatic API documentation through OpenAPI

## Technology Stack

- Python
- FastAPI
- Uvicorn

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/veyda-fastapi-starter.git
cd veyda-fastapi-starter
```

Replace `YOUR-USERNAME` with your GitHub username after publishing the repository.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Start the server

```bash
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

### 6. Open the API documentation

Visit:

http://127.0.0.1:8001/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Basic health-check response |
| GET | `/system/info` | Application metadata and UTC timestamp |

## Planned Features

- User authentication
- JWT-based access control
- Role-based permissions
- SQLAlchemy database integration
- Multi-tenant company management
- Automated tests

These features are planned and are not part of the initial release.

## Contributing

Contributions, bug reports, documentation improvements, and suggestions are welcome.

Please open an issue to discuss substantial changes before submitting a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file.

## Project Independence

VEYDA FastAPI Starter Kit is an independent open-source project. It does not include the proprietary source code, databases, credentials, or business logic of VEYDA AI OS.
