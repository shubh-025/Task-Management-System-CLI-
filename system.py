import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import date

class TaskManagementSystem:
    
    # this constructor is automatically called when we create a new TaskManagementSystem object
    def __init__(self, task_file, worker_file):
        print(f"Initializing system with {task_file} and {worker_file}...")
        self.task_file = task_file
        self.worker_file = worker_file

        # Call our new load_data method
        self.load_data()

    

    # here we LOAD data from CSVs into Pandas DataFrames.
    def load_data(self):
        try:
            self.tasks_df = pd.read_csv(self.task_file)
            self.tasks_df.set_index('task_id', inplace=True, drop=False)       # Use task_id as the DataFrame index
        except FileNotFoundError:
            print(f"Warning: {self.task_file} not found. Creating new DataFrame.")
            self.tasks_df = pd.DataFrame(columns=['task_id', 'title', 'description', 'status', 'assigned_to', 'due_date'])
            self.tasks_df.set_index('task_id', inplace=True, drop=False)

        try:
            self.workers_df = pd.read_csv(self.worker_file)
            self.workers_df.set_index('worker_id', inplace=True, drop=False)   # Use worker_id as the index
        except FileNotFoundError:
            print(f"Warning: {self.worker_file} not found. Creating new DataFrame.")
            self.workers_df = pd.DataFrame(columns=['worker_id', 'name', 'role'])
            self.workers_df.set_index('worker_id', inplace=True, drop=False)

        print("...Data loaded successfully.")
        
        # here try and except help us if we encounter an error(no tasks or workers files found)
        # in that case create new empty dataframes with same coloumn names



    # saving current dataframe back to csv file
    def save_data(self):
        try:
            # We save without the pandas index, as we already have task_id/worker_id columns
            self.tasks_df.to_csv(self.task_file, index=False)
            self.workers_df.to_csv(self.worker_file, index=False)
            print("...Data saved successfully.")
        except Exception as e:
            print(f"Error saving data: {e}")


    # Helper function to get a new unique task id
    def get_next_task_id(self):
        if self.tasks_df.empty:
            return 1001             # by default we are starting with 1001 if no tasks present
        return self.tasks_df['task_id'].max() + 1



    # --- Owner Methods ------------------------------------------------

    # Creates a new task and adds it to the tasks_df
    def create_task(self, title, description, due_date):
        new_id = self.get_next_task_id()

        # Create a new row as a dictionary
        new_task = {
            'task_id': new_id,
            'title': title,
            'description': description,
            'status': 'PENDING',
            'assigned_to': np.nan, # Use numpy.nan for empty/null values
            'due_date': due_date
        }

        # Create a small DataFrame for the new task
        new_task_df = pd.DataFrame([new_task])
        new_task_df.set_index('task_id', inplace=True, drop=False)

        # Use pd.concat to add the new row to the main DataFrame
        self.tasks_df = pd.concat([self.tasks_df, new_task_df])
        print(f"Task {new_id} '{title}' created.")
        self.save_data()
    

    # Assigns a task to a worker using .loc for precise editing.
    def assign_task(self, task_id, worker_id):
        if task_id not in self.tasks_df.index:
            print(f"Error: Task ID {task_id} not found.")
            return
        if worker_id not in self.workers_df.index:
            print(f"Error: Worker ID {worker_id} not found.")
            return

        # Use .loc to find the row by its index (task_id) and set the column & update csv file
        self.tasks_df.loc[task_id, 'assigned_to'] = worker_id
        self.tasks_df.loc[task_id, 'status'] = 'IN_PROGRESS' 

        worker_name = self.workers_df.loc[worker_id, 'name']
        print(f"Task {task_id} assigned to {worker_name}.")
        self.save_data()

    
    # --- Owner adds and deletes workers ---

    # Helper function to get a new unique worker id
    def get_next_worker_id(self):
        if self.workers_df.empty:
            return "W01"            # by default we are starting with W01 if no workers present
        
        try:
            last_id_num = self.workers_df['worker_id'].str.strip('W').astype(int).max()
            new_id_num = last_id_num + 1
        except Exception as e:
            # Fallback if names are not in W01 format
            print(f"Error parsing worker IDs: {e}. Using a fallback count.")
            new_id_num = self.workers_df.shape[0] + 1 # Get total number of rows + 1
            
        return f"W{new_id_num:02d}"


    # Owner Function: Adds a new worker to workers_df.
    def add_worker(self, name, role):
        new_id = self.get_next_worker_id()
        
        # Create new worker as a dictionary
        new_worker = {
            'worker_id': new_id,
            'name': name,
            'role': role
        }
        
        # Convert to a 1-row DataFrame (just like create_task)
        new_worker_df = pd.DataFrame([new_worker])
        new_worker_df.set_index('worker_id', inplace=True, drop=False)
        
        # Concat with the main workers_df
        self.workers_df = pd.concat([self.workers_df, new_worker_df])
        
        self.save_data() # Auto-save the new worker list
        print(f"Worker {name} ({new_id}) added successfully.")


    # Owner Function: Removes a worker and unassigns their tasks.
    def remove_worker(self, worker_id):
        if worker_id not in self.workers_df.index:
            print(f"Error: Worker ID {worker_id} not found.")
            return

        worker_name = self.workers_df.loc[worker_id, 'name']

        tasks_to_unassign = self.tasks_df[self.tasks_df['assigned_to'] == worker_id].index
        
        if not tasks_to_unassign.empty:
            print(f"Unassigning {len(tasks_to_unassign)} tasks from {worker_name}...")
            # Set 'assigned_to' to NaN 
            self.tasks_df.loc[tasks_to_unassign, 'assigned_to'] = np.nan
            # Also reset their status to PENDING
            self.tasks_df.loc[tasks_to_unassign, 'status'] = 'PENDING'
        
        # --- Now, remove the worker from workers_df ----
        self.workers_df = self.workers_df.drop(worker_id)
        
        self.save_data() # Auto-save both files (tasks.csv and workers.csv)
        print(f"Worker {worker_name} ({worker_id}) removed successfully.")
        print("Their tasks are now PENDING and unassigned.")

    
    
    # --- Worker Methods --------------------------------------------------

    # marks a task as 'COMPLETED'
    def complete_task(self, task_id):
        if task_id not in self.tasks_df.index:
            print(f"Error: Task ID {task_id} not found.")
            return

        self.tasks_df.loc[task_id, 'status'] = 'COMPLETED'
        print(f"Task {task_id} marked as COMPLETED.")
        self.save_data()

    #  Filters the DataFrame to find tasks for one worker.
    def get_worker_tasks(self, worker_id):
        if worker_id not in self.workers_df.index:
            print(f"Error: Worker ID {worker_id} not found.")
            return pd.DataFrame() # Return empty DataFrame

        # This is a core Pandas query (boolean mask)
        worker_tasks_df = self.tasks_df[self.tasks_df['assigned_to'] == worker_id]

        # Filter out completed tasks (another boolean mask)
        pending_tasks = worker_tasks_df[worker_tasks_df['status'] != 'COMPLETED']
        return pending_tasks

    

    # --- Report Methods --------------------------------------------------------

    # Generates a Matplotlib pie chart of task statuses.
    def generate_status_report(self):
        print("Generating task status report...")
        if self.tasks_df.empty:
            print("No tasks to report on.")
            return

        # Use pandas .value_counts() to get the counts of each status
        status_counts = self.tasks_df['status'].value_counts()

        # Use Matplotlib to create a pie chart
        plt.figure(figsize=(8, 8))
        plt.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%', startangle=140)
        plt.title('Distribution of Task Statuses')
        plt.axis('equal')  # Ensures pie is drawn as a circle.

        print("Showing plot... Close the plot window to continue.")
        plt.show() # This will pop open a new window with your chart
       
    # Generates a Matplotlib bar chart of tasks per worker.
    def generate_workload_report(self):
        print("Generating worker workload report...")
        if self.tasks_df.empty:
            print("No tasks to report on.")
            return

        # We only want to see 'IN_PROGRESS' or 'PENDING' tasks for workload
        # .isin() checks if the status is in the given list
        active_tasks_df = self.tasks_df[self.tasks_df['status'].isin(['PENDING', 'IN_PROGRESS'])]

        if active_tasks_df.empty:
            print("No active tasks to report on.")
            return

        # Use pandas .groupby() to bucket tasks by worker, then .count()
        workload = active_tasks_df.groupby('assigned_to')['task_id'].count()

        if workload.empty:
            print("No workers have active tasks assigned.")
            return

        # Map the Worker IDs (W01) to Worker Names (Shubh)
        # We use the workers_df 'name' Series for this
        worker_names = self.workers_df['name']
        workload = workload.rename(worker_names) # Makes the chart plot 'Shubh' instead of 'W01'

        # Use Matplotlib to create a bar chart
        plt.figure(figsize=(10, 6))
        workload.plot(kind='bar', color='skyblue')
        plt.title('Active Task Workload per Worker')
        plt.xlabel('Worker')
        plt.ylabel('Number of Active Tasks')
        plt.xticks(rotation=45)
        plt.tight_layout() # Adjusts plot to prevent labels from overlapping

        print("Showing plot... Close the plot window to continue.")
        plt.show() # This will pop open a new window with your chart