
# CLI Task Manager

## Description
A command-line task management application built using Python.
It allows users to add, list, complete and delete tasks.
Tasks are stored in a JSON file.

## Features
- Add new tasks.
- List all tasks.
- Mark tasks as completed.
- Delete tasks.
- Filter tasks by status.
- Filter tasks by due date.
- Store tasks in a JSON file.
- Validate due dates.
- Automated testing using pytest.
- Installable command-line interface using argparse.

## Technologies Used
- Python 3
- Argparse
- JSON
- Pytest

## Project Structure

CLI-Task-Manager/
- task_manager.py
- tasks.json (created automatically)
- README.md
- requirements.txt
- pyproject.toml
- tests/
  - test_task_manager.py

## Installation

1. Clone this repository:

   git clone https://github.com/your-username/CLI-Task-Manager.git

2. Open the project folder:

   cd CLI-Task-Manager

3. Install dependencies:

   python -m pip install -r requirements.txt

4. Install the project:

   python -m pip install -e .

## Usage

Add a task:

task-manager add "Complete Python project" --due 2027-01-20

List all tasks:

task-manager list

Filter by status:

task-manager list --status pending

Filter by due date:

task-manager list --due-date 2027-01-20

Complete a task:

task-manager complete 1

Delete a task:

task-manager delete 1

View help:

task-manager --help

## Running Tests

Run the following command:

pytest -v

## Data Storage

Tasks are saved in tasks.json.
The file is created automatically when the first task is added.
