from system import TaskManagementSystem
import sys
import pandas as pd

# --- Rich Theme Setup ---
# We import 'rich' library to add colors and better tables.
try:
    from rich.console import Console
    from rich.table import Table
    console = Console()
except ImportError:
    print("ERROR: 'rich' library not found. Please install it to run this file:")
    print("pip install rich")
    sys.exit(1)

# Define our styled print functions
def print_header(text):
    console.print(text, style="bold cyan")
def print_subheader(text):
    console.print(text, style="bold blue")
def print_success(text):
    console.print(text, style="bold green")
def print_warning(text):
    console.print(text, style="yellow")
def print_error(text):
    console.print(text, style="bold red")
def print_rule(text):
    console.rule(f"[bold blue]{text}[/bold blue]", characters="=")
# --- End Rich Setup ------------------------------------


# Helper function to print a DataFrame nicely.
def print_dataframe(df):
    
    if df.empty:
        print_warning("No items to display.")
        return # Exit the function
        
   # By default, assume we are printing tasks
    columns_to_show = ['task_id', 'title', 'status', 'assigned_to', 'due_date']

    # BUT, if we see a 'worker_id' column, switch to worker columns
    if 'worker_id' in df.columns:
        columns_to_show = ['worker_id', 'name', 'role']
        
    # Filter for columns that actually exist in the DataFrame
    existing_columns = [col for col in columns_to_show if col in df.columns]

    # Create the rich table
    table = Table(show_header=True, header_style="bold magenta")
    for column in existing_columns:
        table.add_column(column, overflow="fold")
    for index, row in df.iterrows():
        table.add_row(*[str(row[col]) for col in existing_columns])
        
    console.print(table)

# Menu for the Owner.
def owner_menu(system):
    
    while True:
        print_header("\n--- Owner Menu ---")
        print("1. Create New Task")
        print("2. Assign Task to Worker")
        print("3. View All Tasks")
        print("4. View All Workers")
        print("5. Generate Reports")
        print("6. Add New Worker")
        print("7. Remove Worker")
        print("0. Go Back")
        choice = input("Enter choice: ")

        if choice == '1':
            title = input("Enter task title: ")
            desc = input("Enter task description: ")
            due = input("Enter due date (YYYY-MM-DD): ")
            system.create_task(title, desc, due)
            print_success(f"Task '{title}' created.")
        
        elif choice == '2':
            try:
                task_id = int(input("Enter Task ID to assign: "))
                worker_id = input("Enter Worker ID to assign to (e.g., W01): ").strip().upper()
                
                if task_id not in system.tasks_df.index:
                    print_error(f"Error: Task ID {task_id} not found.")
                elif worker_id not in system.workers_df.index:
                    print_error(f"Error: Worker ID {worker_id} not found.")
                else:
                    system.assign_task(task_id, worker_id)
                    print_success(f"Task {task_id} assigned.")
            except ValueError:
                print_error("Invalid input. Task ID must be a number.")
        
        elif choice == '3':
            print_subheader("\n--- All Tasks ---")
            print_dataframe(system.tasks_df)
        
        elif choice == '4':
            print_subheader("\n--- All Workers ---")
            print_dataframe(system.workers_df)
        
        elif choice == '5':
            print_subheader("\n--- Generate Reports ---")
            report_choice = input(" (1) Task Status Report or (2) Worker Workload Report? ")
            if report_choice == '1':
                system.generate_status_report()
            elif report_choice == '2':
                system.generate_workload_report()
            else:
                print_warning("Invalid choice.")
        
        elif choice == '6':
            print_subheader("\n--- Add New Worker ---")
            name = input("Enter new worker's full name: ")
            role = input("Enter new worker's role (e.g., Developer): ")
            system.add_worker(name, role)
            print_success(f"Worker {name} added.")
            
        elif choice == '7':
            print_subheader("\n--- Remove Worker ---")
            worker_id = input("Enter Worker ID to remove (e.g., W01): ").strip().upper()
            if worker_id not in system.workers_df.index:
                 print_error(f"Error: Worker ID {worker_id} not found.")
            else:
                system.remove_worker(worker_id)
                print_success(f"Worker {worker_id} removed.")
            
        elif choice == '0':
            break
        
        else:
            print_warning("Invalid choice, please try again.")

# Menu for the Worker.
def worker_menu(system, worker_id):
    
    try:
        worker_name = system.workers_df.loc[worker_id, 'name']
        print_success(f"\nWelcome, {worker_name}!")
    except KeyError:
        print_error("Error: Your worker ID no longer exists in the system.")
        return 

    while True:
        print_header("\n--- Worker Menu ---")
        print("1. View My Pending Tasks")
        print("2. Complete a Task")
        print("0. Go Back")
        choice = input("Enter choice: ")

        if choice == '1':
            print_subheader("\n--- My Pending Tasks ---")
            my_tasks = system.get_worker_tasks(worker_id)
            print_dataframe(my_tasks) 
        
        elif choice == '2':
            try:
                task_id = int(input("Enter Task ID to complete: "))
                my_tasks_ids = system.get_worker_tasks(worker_id).index
                
                if task_id in my_tasks_ids:
                    system.complete_task(task_id)
                    print_success(f"Task {task_id} completed!")
                else:
                    print_error(f"Error: Task {task_id} is not your pending task.")
            except ValueError:
                print_error("Invalid input. Task ID must be a number.")
        
        elif choice == '0':
            break
        
        else:
            print_warning("Invalid choice, please try again.")

# Main entry point of the application.
def main():
    
    system = TaskManagementSystem(task_file='tasks.csv', worker_file='workers.csv')

    print_rule("Analytical Task Management System")
    
    while True:
        print_header("\n--- Main Menu ---")
        print("Are you an (1) Owner or (2) Worker?")
        print("Enter (0) to exit.")
        role = input("Enter choice: ")

        if role == '1':
            owner_menu(system)
        
        elif role == '2':
            worker_id = input("Enter your Worker ID (e.g., W01): ").strip().upper()
            if worker_id in system.workers_df.index:
                worker_menu(system, worker_id)
            else:
                print_error("Invalid Worker ID. Please try again.")
        
        elif role == '0':
            print_subheader("Exiting.")
            sys.exit()
        
        else:
            print_warning("Invalid role.")

if __name__ == "__main__":
    main()