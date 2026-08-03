# Debian Personal Assistant

A lightweight modular assistant written in Python for Debian Linux.


# Medical AI Assistant

AI-assisted trauma CT analysis framework.

## Features

- Fracture detection
- Humerus model
- Rib model
- Scapula model
- Consistency checker
- JSON report generation
- Human-readable report generation

## Features

- Plugin system
- Weather
- Network information
- System diagnostics
- Calculator
- Backup
- Logging
- Command history

## Requirements

- Python 3.11+
- Debian 12
- requests

## Installation

```bash
git clone ...
cd assistant
python3 assistant.py
```

## Available Commands

| Command | Description |
|---------|-------------|
| hello | Greeting |
| weather | Weather forecast |
| network | Network information |
| doctor | System diagnostics |
| calc | Calculator |
| backup | Backup project |
| plugins | Show installed plugins |
| version | Show version |

## Project Structure

```
assistant/
├── assistant.py
├── commands.py
├── plugin_loader.py
├── plugins/
├── logger.py
├── version.py
└── README.md
```

## Version

Current version: **3.1**
## Acknowledgements

This project was designed and developed by Robert,
with technical assistance from ChatGPT.


