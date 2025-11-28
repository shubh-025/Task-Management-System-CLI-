# Task Management System

##  Project Description
This is a **command-line based Task Management System** developed as part of an M.Tech lab course.

The system features **Owner** and **Worker** roles with distinct capabilities.

The core libraries used:
- **Pandas** for in-memory data storage and manipulation
- **NumPy** for efficient data handling
- **Matplotlib** for analytics & visualization

---

## 🧠 Core Capabilities

### ✅ System-Level Features
| Feature | Description |
|---------|-------------|
| Clean Terminal UI | Beautiful UI using `rich` — colored text & tables |
| Persistent Storage | Data stored in `tasks.csv` and `workers.csv` |
| Auto Save | All changes are instantly written to CSV files |
| Modular OOP Design | Fully encapsulated inside `TaskManagementSystem` class |

---

### 👤 Owner Features
| Action | Description |
|--------|-------------|
| Create Task | Add tasks to system |
| Assign Task | Assign tasks to workers |
| Worker Management | Add / Remove workers |
| View All Tasks / Workers | Display full tables |
| Status Report | Pie chart of task status (Pending / In‑Progress / Completed) |
| Workload Report | Bar chart of active tasks per worker |

---

### 👷 Worker Features
| Action | Description |
|--------|-------------|
| View Assigned Tasks | Shows tasks assigned to the worker |
| Mark Task Completed | Changes task status to `COMPLETED` |

---

##  Technology Stack

| Component | Technology Used |
|----------|----------------|
| Language | Python 3 |
| Dataframe operations | Pandas, NumPy |
| Visualizations | Matplotlib |

---

## 📂 Project Structure

```
├── system.py        # All business logic (OOP)
├── main.py          # UI + menu-based terminal interaction
├── tasks.csv        # Task persistence
├── workers.csv      # Worker persistence
└── README.md
```

---

## 🚀 How to Run

### 1. Create Virtual Environment
```
python -m venv venv
```

### 2. Activate Environment
Windows:
```
venv\Scripts\activate
```

Mac/Linux:
```
source venv/bin/activate
```

### 3. Install Dependencies
```
pip install pandas numpy matplotlib
```

### 4. Run the Application
```
python main.py
```

---

## 🧩 Code Structure Overview

### `system.py` — **Engine / Backend**
- Holds DataFrames (`tasks` and `workers`)
- Implements business logic
- Handles save / load to CSV
- Generates charts (reports)

### `main.py` — **Interface**
- Handles all CLI UI using Rich
- Menus for Owner and Worker
- Calls backend methods

---

##  End Notes

✅ Simple  
✅ Modular  
✅ Analytical  

> Designed for productivity. Built for clarity. ✨
