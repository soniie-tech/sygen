# SyGen

A Python-based scaffolding tool built by Sally.

## Installation

```bash
pip install .
```

## Usage

```bash
# Generate a React component
sygen react --name Button --author Sally --props color,size

# Generate a FastAPI endpoint
sygen fastapi --name users --author Sally --methods GET,POST,DELETE

# Generate a CRUD structure
sygen crud --name Product --author Sally --fields name,price,stock

# Inject code into a file
sygen inject --file app.py --marker "# INJECT" --code "import Button"
```

## Author
Sally
