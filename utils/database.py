
import sqlite3

DB_NAME = "smartlife.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Study Planner
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS study_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject TEXT,
            topic TEXT,
            study_date TEXT,
            hours INTEGER
        )
    """)

    # Expense Tracker
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            amount REAL,
            category TEXT,
            expense_date TEXT
        )
    """)

    # Notes and Reminders
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            note TEXT,
            reminder_date TEXT
        )
    """)

    # Habit Tracker
        # Career Tracker
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS career_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            career_goal TEXT,
            skill_name TEXT UNIQUE,
            progress INTEGER
        )
    """)

    conn.commit()
    conn.close()


# Add Study Task
def add_study_task(subject, topic, date, hours):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO study_tasks
        (subject, topic, study_date, hours)
        VALUES (?, ?, ?, ?)""",
        (subject, topic, str(date), hours)
    )

    conn.commit()
    conn.close()


# Add Expense
def add_expense(name, amount, category, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO expenses
        (name, amount, category, expense_date)
        VALUES (?, ?, ?, ?)""",
        (name, amount, category, str(date))
    )

    conn.commit()
    conn.close()


# Add Note
def add_note(title, note, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO notes
        (title, note, reminder_date)
        VALUES (?, ?, ?)""",
        (title, note, str(date))
    )

    conn.commit()
    conn.close()


# Get Study Tasks
def get_study_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM study_tasks")
    data = cursor.fetchall()

    conn.close()
    return data


# Get Expenses
def get_expenses():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    data = cursor.fetchall()

    conn.close()
    return data


# Get Notes
def get_notes():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes")
    data = cursor.fetchall()

    conn.close()
    return data


# Get Habits
def get_habits(date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """SELECT habit_name, completed
        FROM habit_logs
        WHERE habit_date = ?""",
        (str(date),)
    )

    data = cursor.fetchall()

    conn.close()
    return data


# Update Habit
def update_habit(habit_name, date, completed):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO habit_logs
        (habit_name, habit_date, completed)
        VALUES (?, ?, ?)
        ON CONFLICT(habit_name, habit_date)
        DO UPDATE SET completed = excluded.completed
    """, (habit_name, str(date), int(completed)))

    conn.commit()
    conn.close()

def get_career_progress():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT career_goal, skill_name, progress FROM career_progress")
    data = cursor.fetchall()

    conn.close()
    return data


def update_career_progress(career, skill, progress):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO career_progress (career_goal, skill_name, progress)
        VALUES (?, ?, ?)
        ON CONFLICT(skill_name)
        DO UPDATE SET
            career_goal = excluded.career_goal,
            progress = excluded.progress
    """, (career, skill, progress))

    conn.commit()
    conn.close()

# Update Note
def update_note(note_id, title, note, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE notes
        SET title = ?, note = ?, reminder_date = ?
        WHERE id = ?
    """, (title, note, str(date), note_id))

    conn.commit()
    conn.close()


# Delete Note
def delete_note(note_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    conn.commit()
    conn.close()

# Update Study Task
def update_study_task(task_id, subject, topic, date, hours):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE study_tasks
        SET subject = ?, topic = ?, study_date = ?, hours = ?
        WHERE id = ?
    """, (subject, topic, str(date), hours, task_id))

    conn.commit()
    conn.close()


# Delete Study Task
def delete_study_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM study_tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()


# Update Expense
def update_expense(expense_id, name, amount, category, date):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE expenses
        SET name = ?, amount = ?, category = ?, expense_date = ?
        WHERE id = ?
    """, (name, amount, category, str(date), expense_id))

    conn.commit()
    conn.close()


# Delete Expense
def delete_expense(expense_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

