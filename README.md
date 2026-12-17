# Python DevOps Toolkit

## Project Description
Python DevOps Toolkit is a command-line automation project developed using Python.

It includes tools for:
- Log file parsing
- Server health checking
- Resource monitoring
- Command-line automation using argparse
- Pre-commit hooks for code quality

## Technologies Used
- Python
- Linux / Ubuntu
- Git and GitHub
- Pre-commit
- Shell scripting

## Project Structure

```text
python-devops-toolkit/
│
├── main.py
├── devops_script.py
├── log_parser.py
├── server_health.py
├── resource_monitor.py
├── sample.log
├── .pre-commit-config.yaml
└── README.md
```

## Usage Examples

### 1. Run Main CLI
```bash
python main.py .
```

### 2. Display Help
```bash
python main.py --help
```

### 3. Run Python DevOps Script
```bash
python devops_script.py
```

## Pre-commit Hooks

This project uses pre-commit hooks to:
- Remove trailing whitespace
- Fix end-of-file formatting
- Validate commit messages using Conventional Commits

Run all hooks:

```bash
pre-commit run --all-files
```

## Author
DevOps Coursework Project
