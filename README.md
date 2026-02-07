# In-Memory Console Todo Application

A simple console-based todo application that stores todos in memory. This application allows users to manage their tasks through a command-line interface.

## Features

- Add new todos
- View all todos in a list
- Mark todos as complete
- Update todo descriptions
- Delete todos

## Installation

This application requires Python 3.13 or higher. Install the dependencies using:

```bash
uv sync
```

## Usage

Run the application using:

```bash
python src/main.py
```

Or if installed as a package:

```bash
todo-app
```

## How to Use

1. Start the application
2. Choose from the menu options:
   - Option 1: Add a new todo
   - Option 2: List all todos
   - Option 3: Update a todo description
   - Option 4: Mark a todo as complete
   - Option 5: Delete a todo
   - Option 6: Exit the application

## Note

This is an in-memory application, meaning all data is lost when the application exits. This is by design as specified in the requirements.
