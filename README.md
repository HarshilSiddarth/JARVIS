# JARVIS - Personal AI Assistant

A modular, software-first personal assistant built using Python.

## Current Version

JARVIS v0.1

## Current Features

- Terminal-based interaction
- Local persistent memory
- Save information using key-value pairs
- Recall saved information
- List stored memories
- Delete stored memories

## Requirements

- Python 3.11 or newer
- Windows / PowerShell
- VS Code recommended

## Setup

Create a virtual environment:

python -m venv .venv

Activate it:

.\.venv\Scripts\Activate.ps1

## Run

python app.py

## Test

python -m unittest discover -s tests -v

## Architecture

- app.py: Application entry point
- jarvis/assistant.py: Command coordinator
- jarvis/memory.py: Persistent memory service
- tests/: Unit tests
- data/: Local application data

## Future Plans

- Voice interaction
- LLM integration
- Context-aware memory
- Tool and application control
- Vision and multimodal capabilities