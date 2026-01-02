"""
Test script to verify the todo application functionality.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.task import Task
from src.services.task_manager import TaskManager


def test_task_creation():
    """Test basic task creation and validation."""
    print("Testing Task Creation...")

    # Test valid task creation
    try:
        task = Task(id=1, title="Test Task", description="This is a test task")
        print(f"[PASS] Created task: {task}")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "This is a test task"
        assert task.completed == False
        print("[PASS] Task attributes are correct")
    except Exception as e:
        print(f"[FAIL] Error creating task: {e}")
        return False

    # Test title validation
    try:
        invalid_task = Task(id=2, title="", description="Empty title should fail")
        print("[FAIL] Empty title should have failed validation")
        return False
    except ValueError:
        print("[PASS] Empty title correctly rejected")

    # Test long title validation
    try:
        long_title = "A" * 201  # 201 characters, exceeds limit
        invalid_task = Task(id=3, title=long_title, description="Long title should fail")
        print("[FAIL] Long title should have failed validation")
        return False
    except ValueError:
        print("[PASS] Long title correctly rejected")

    return True


def test_task_manager():
    """Test the task manager functionality."""
    print("\nTesting Task Manager...")

    tm = TaskManager()

    # Test adding a task
    try:
        task = tm.add_task("Test Task", "This is a test")
        print(f"[PASS] Added task: ID {task.id}, Title: {task.title}")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "This is a test"
    except Exception as e:
        print(f"[FAIL] Error adding task: {e}")
        return False

    # Test getting all tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 1
    print(f"[PASS] Retrieved {len(tasks)} task(s)")

    # Test getting task by ID
    retrieved_task = tm.get_task_by_id(1)
    assert retrieved_task is not None
    assert retrieved_task.id == 1
    print("[PASS] Task retrieved by ID successfully")

    # Test updating task
    success = tm.update_task(1, title="Updated Task", description="Updated description")
    assert success == True
    updated_task = tm.get_task_by_id(1)
    assert updated_task.title == "Updated Task"
    assert updated_task.description == "Updated description"
    print("[PASS] Task updated successfully")

    # Test toggling task status
    assert updated_task.completed == False
    success = tm.toggle_task_status(1)
    assert success == True
    toggled_task = tm.get_task_by_id(1)
    assert toggled_task.completed == True
    print("[PASS] Task status toggled successfully")

    # Test deleting task
    success = tm.delete_task(1)
    assert success == True
    deleted_task = tm.get_task_by_id(1)
    assert deleted_task is None
    print("[PASS] Task deleted successfully")

    return True


def main():
    """Run all tests."""
    print("Running Todo Application Tests...\n")

    success = True
    success &= test_task_creation()
    success &= test_task_manager()

    if success:
        print("\n[PASS] All tests passed!")
    else:
        print("\n[FAIL] Some tests failed!")
        sys.exit(1)


if __name__ == "__main__":
    main()