"""
Main application for the todo console application.
"""
from typing import Optional
from src.services.task_manager import TaskManager


class TodoApp:
    """
    Main application class for the todo console application.
    """
    def __init__(self):
        """Initialize the todo application."""
        self.task_manager = TaskManager()

    def display_menu(self) -> None:
        """Display the main menu options."""
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*50)

    def get_user_choice(self) -> str:
        """
        Get user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\nApplication interrupted. Exiting...")
            return "6"

    def add_task(self) -> None:
        """Add a new task to the application."""
        print("\n--- Add New Task ---")

        try:
            title = input("Enter task title (required): ").strip()
            if not title:
                print("Error: Title cannot be empty.")
                return

            description = input("Enter task description (optional, press Enter to skip): ").strip()
            if not description:
                description = None

            task = self.task_manager.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_tasks(self) -> None:
        """Display all tasks in the application."""
        print("\n--- View All Tasks ---")
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"{'ID':<4} {'Status':<8} {'Title':<30} {'Description'}")
        print("-" * 70)
        for task in tasks:
            status = "✓ Done" if task.completed else "○ Todo"
            title_preview = task.title[:25] + "..." if len(task.title) > 25 else task.title
            desc_preview = task.description[:20] + "..." if task.description and len(task.description) > 20 else task.description or "No description"
            print(f"{task.id:<4} {status:<8} {title_preview:<30} {desc_preview}")

    def update_task(self) -> None:
        """Update an existing task."""
        print("\n--- Update Task ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to update.")
            return

        try:
            task_id_str = input("Enter the ID of the task to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"Current task: {task}")
            print("Leave blank to keep current value.")

            new_title = input(f"Enter new title (current: '{task.title}'): ").strip()
            new_title = new_title if new_title else None

            new_description = input(f"Enter new description (current: '{task.description}'): ").strip()
            new_description = new_description if new_description else None

            if self.task_manager.update_task(task_id, new_title, new_description):
                print("Task updated successfully!")
            else:
                print("Failed to update task. Please check the inputs.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self) -> None:
        """Delete an existing task."""
        print("\n--- Delete Task ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to delete.")
            return

        try:
            task_id_str = input("Enter the ID of the task to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                if self.task_manager.delete_task(task_id):
                    print("Task deleted successfully!")
                else:
                    print("Failed to delete task.")
            else:
                print("Deletion cancelled.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def toggle_task_status(self) -> None:
        """Toggle the status of an existing task."""
        print("\n--- Toggle Task Status ---")

        if not self.task_manager.get_all_tasks():
            print("No tasks available to toggle.")
            return

        try:
            task_id_str = input("Enter the ID of the task to toggle: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_manager.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            if self.task_manager.toggle_task_status(task_id):
                new_status = "completed" if task.completed else "incomplete"
                print(f"Task status updated! Task is now {new_status}.")
            else:
                print("Failed to toggle task status.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self) -> None:
        """Run the main application loop."""
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_status()
            elif choice == "6":
                print("\nThank you for using the Todo Application. Goodbye!")
                break
            else:
                print("\nInvalid choice. Please enter a number between 1 and 6.")

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()