
import json
import pytest
import task_manager


# Test 1: Add a task successfully
def test_add_task(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Learn Python", "2027-01-20")

    tasks = task_manager.load_tasks()

    assert len(tasks) == 1
    assert tasks[0]["title"] == "Learn Python"
    assert tasks[0]["status"] == "pending"


# Test 2: Complete a task
def test_complete_task(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Study Python")
    task_manager.complete_task(1)

    tasks = task_manager.load_tasks()

    assert tasks[0]["status"] == "completed"


# Test 3: Delete a task
def test_delete_task(tmp_path, monkeypatch):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Finish assignment")
    task_manager.delete_task(1)

    tasks = task_manager.load_tasks()

    assert len(tasks) == 0


# Test 4: Filter tasks by status
def test_filter_by_status(tmp_path, monkeypatch, capsys):
    file_path = tmp_path / "tasks.json"
    monkeypatch.setattr(task_manager, "TASKS_FILE", file_path)

    task_manager.add_task("Task One")
    task_manager.add_task("Task Two")
    task_manager.complete_task(1)

    task_manager.list_tasks(status="completed")

    output = capsys.readouterr().out

    assert "Task One" in output
    assert "Task Two" not in output


# Test 5: Invalid date
def test_invalid_date():
    with pytest.raises(task_manager.argparse.ArgumentTypeError):
        task_manager.validate_date("20-01-2027")
