# Grade & Tax Analyzer API

This is a FastAPI-based web application that provides API endpoints for analyzing student grades and calculating tax based on age and income.

## Features

- Analyze grades based on subject marks and provide detailed grade reports.
- Calculate tax payable based on age, income, and tax slabs.
- Combined endpoint to perform both grade analysis and tax calculation in a single request.
- Modern, scalable project structure with best practices.
- Interactive API documentation available via Swagger UI.

## Project Structure

app/
├── main.py # Main FastAPI app initializer
├── config.py # Configuration settings
├── logic.py # Business logic functions
├── models/ # Pydantic request and response schemas
└── routes/ # API route definitions
requirements.txt # Python dependencies
README.md # This document

## Installation

1. Clone the repository.

2. Create and activate a Python virtual environment:

python -m venv venv
source venv/bin/activate # Linux/macOS
venv\Scripts\activate # Windows

3. Install dependencies:

pip install -r requirements.txt

## Running the Application

Start the server with this command:

uvicorn app.main:app --reload

The API will be available at `http://127.0.0.1:8000`.

## API Documentation

Interactive API docs are available at:

- Swagger UI: `http://127.0.0.1:8000/api/v1/docs`
- ReDoc: `http://127.0.0.1:8000/api/v1/redoc`

## Endpoints

- `POST /api/v1/grade` — Analyze student grades.
- `POST /api/v1/tax` — Calculate tax payable.
- `POST /api/v1/analyze` — Perform grade analysis and tax calculation.

## Git Automation Scripts

This project includes automation scripts to simplify common Git operations (add, commit, push) with a single command.

# Available Scripts
git_update.sh — For Linux/macOS users

git_update.bat — For Windows users

## Usage Instructions

Open your terminal (Git Bash or shell on Linux/macOS, Command Prompt on Windows).

Navigate to the project root directory, e.g.,

# bash
cd /path/to/Grade_tax_analyzer

Run the script with a commit message argument:

On Linux/macOS:

# bash
./git_update.sh "Your commit message here"
(Make sure the script is executable with chmod +x git_update.sh)

On Windows:

# text
git_update.bat Your commit message here

If no message is provided, the default message "Update project" will be used.

## License

This project is open source and free to use.
