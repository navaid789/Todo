"""
Demonstration script for the todo application.
This script demonstrates all the main features of the todo application.
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models.task import Task
from src.services.task_manager import TaskManager


def demo_task_creation():
    """Demonstrate task creation."""
    print("=== DEMONSTRATING TASK CREATION ===")

    # Create a task manager
    tm = TaskManager()

    # Add some tasks
    task1 = tm.add_task("Buy groceries", "Milk, bread, eggs, and vegetables")
    print(f"Added: {task1}")

    task2 = tm.add_task("Complete project", "Finish the todo application project")
    print(f"Added: {task2}")

    task3 = tm.add_task("Call mom", "Catch up with family")
    print(f"Added: {task3}")

    print()


def demo_view_tasks():
    """Demonstrate viewing tasks."""
    print("=== DEMONSTRATING VIEW TASKS ===")

    tm = TaskManager()

    # Add some tasks
    tm.add_task("Buy groceries", "Milk, bread, eggs, and vegetables")
    tm.add_task("Complete project", "Finish the todo application project")
    tm.add_task("Call mom", "Catch up with family")

    # View all tasks
    tasks = tm.get_all_tasks()
    print(f"Total tasks: {len(tasks)}")

    print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
    print("-" * 70)
    for task in tasks:
        status = "[X] Done" if task.completed else "[ ] Todo"
        title_preview = task.title[:25] + "..." if len(task.title) > 25 else task.title
        desc_preview = task.description[:20] + "..." if task.description and len(task.description) > 20 else task.description or "No description"
        print(f"{task.id:<4} {status:<8} {title_preview:<30} {desc_preview}")

    print()


def demo_update_task():
    """Demonstrate updating a task."""
    print("=== DEMONSTRATING UPDATE TASK ===")

    tm = TaskManager()

    # Add a task
    task = tm.add_task("Buy groceries", "Milk, bread, eggs, and vegetables")
    print(f"Original: {task}")

    # Update the task
    tm.update_task(task.id, title="Buy weekly groceries", description="Milk, bread, eggs, vegetables, fruits")
    updated_task = tm.get_task_by_id(task.id)
    print(f"Updated: {updated_task}")

    print()


def demo_toggle_status():
    """Demonstrate toggling task status."""
    print("=== DEMONSTRATING TOGGLE STATUS ===")

    tm = TaskManager()

    # Add a task
    task = tm.add_task("Complete project", "Finish the todo application project")
    print(f"Original: {task}")

    # Toggle status
    tm.toggle_task_status(task.id)
    toggled_task = tm.get_task_by_id(task.id)
    print(f"After toggle: {toggled_task}")

    # Toggle again
    tm.toggle_task_status(task.id)
    toggled_again_task = tm.get_task_by_id(task.id)
    print(f"Toggled back: {toggled_again_task}")

    print()


def demo_delete_task():
    """Demonstrate deleting a task."""
    print("=== DEMONSTRATING DELETE TASK ===")

    tm = TaskManager()

    # Add tasks
    task1 = tm.add_task("Buy groceries", "Milk, bread, eggs, and vegetables")
    task2 = tm.add_task("Complete project", "Finish the todo application project")

    print(f"Before deletion: {len(tm.get_all_tasks())} tasks")
    for task in tm.get_all_tasks():
        print(f"  {task}")

    # Delete a task
    tm.delete_task(task1.id)
    print(f"After deletion: {len(tm.get_all_tasks())} tasks")
    for task in tm.get_all_tasks():
        print(f"  {task}")

    print()


def main():
    """Run the demonstration."""
    print("TODO APPLICATION - FEATURE DEMONSTRATION\n")

    demo_task_creation()
    demo_view_tasks()
    demo_update_task()
    demo_toggle_status()
    demo_delete_task()

    print("Demonstration completed successfully!")


if __name__ == "__main__":
    main()