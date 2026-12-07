
import streamlit as st



import streamlit as st


import streamlit as st
from utils.ai_assistant import generate_ai_response

from utils.database import (
    create_tables,

    # Study Planner
    add_study_task,
    get_study_tasks,
    update_study_task,
    delete_study_task,

    # Expense Tracker
    add_expense,
    get_expenses,
    update_expense,
    delete_expense,

    # Notes and Reminders
    add_note,
    get_notes,
    update_note,
    delete_note,

    # Habit Tracker
    get_habits,
    update_habit,

    # Career Tracker
    get_career_progress,
    update_career_progress
)



# Page Configuration
st.set_page_config(
    page_title="SmartLife AI",
    page_icon="🌟",
    layout="wide"
)


st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background-color: #F1F5F9 !important;
    color: #1E293B !important;
}

/* MAIN TEXT */
.stApp [data-testid="stAppViewContainer"] .main {
    color: #1E293B !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #1E40AF) !important;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

/* HEADINGS */
h1, h2, h3 {
    color: #1E40AF !important;
}


/* FORM LABELS - MAIN PAGE ONLY */
[data-testid="stAppViewContainer"] .main [data-testid="stWidgetLabel"] p,
[data-testid="stAppViewContainer"] .main label {
    color: #334155 !important;
}


/* DATE AND NUMBER INPUT */
.stApp [data-baseweb="input"],
.stApp [data-baseweb="base-input"] {
    background-color: #FFFFFF !important;
    border-radius: 9px !important;
}

/* SELECT BOX */
.stApp [data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border-radius: 9px !important;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #DBEAFE;
    box-shadow: 0 4px 12px rgba(30,64,175,0.08);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #475569 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #1E3A8A !important;
}

/* BUTTONS */
.stButton > button {
    background-color: #2563EB !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: bold;
    padding: 9px 20px;
}

.stButton > button:hover {
    background-color: #1D4ED8 !important;
    color: white !important;
}

/* PROGRESS BAR */
.stProgress > div > div > div {
    background-color: #2563EB !important;
}

/* DIVIDER */
hr {
    border-color: #CBD5E1 !important;
}

/* AI Assistant Chat Text */
[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DBEAFE;
    border-radius: 12px;
    padding: 12px;
}

/* Chat message text */
[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] strong {
    color: #172554 !important;
}

/* Chat Input */
[data-testid="stChatInput"] textarea {
    background-color: #FFFFFF !important;
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
}

/* Sidebar Text Visibility Fix */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #1E40AF) !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] div {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Sidebar Navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* Selected Navigation */
[data-testid="stSidebar"] [role="radio"] p {
    color: #FFFFFF !important;
}

/* SIDEBAR TEXT - FORCE WHITE */
[data-testid="stSidebar"] .stMarkdown p,
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [role="radiogroup"] p,
[data-testid="stSidebar"] [role="radio"] {
    color: #FFFFFF !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

.stApp input::placeholder,
.stApp textarea::placeholder {
    color: #1E293B !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #1E293B !important;
}

/* STREAMLIT INPUT PLACEHOLDERS */
.stApp [data-baseweb="input"] input::placeholder {
    color: #1E293B !important;
    opacity: 1 !important;
}
/* SMARTLIFE AI - CLEAR INPUT FIELDS */

/* Text input and number input */
.stApp [data-testid="stTextInput"] input,
.stApp [data-testid="stNumberInput"] input,
.stApp [data-testid="stDateInput"] input {
    background: #DBEAFE !important;
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    border: 2px solid #60A5FA !important;
    font-size: 16px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* Placeholder text */
.stApp [data-testid="stTextInput"] input::placeholder,
.stApp [data-testid="stNumberInput"] input::placeholder {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

/* Text area */
.stApp [data-testid="stTextArea"] textarea {
    background: #DBEAFE !important;
    color: #172554 !important;
    -webkit-text-fill-color: #172554 !important;
    border: 2px solid #60A5FA !important;
    font-weight: 600 !important;
}

.stApp [data-testid="stTextArea"] textarea::placeholder {
    color: #334155 !important;
    opacity: 1 !important;
}
/* FORCE PLACEHOLDER VISIBILITY */
.stApp div[data-baseweb="base-input"] input::placeholder {
    color: #000000 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #000000 !important;
}

.stApp input[placeholder]::placeholder {
    color: #000000 !important;
    opacity: 1 !important;
    -webkit-text-fill-color: #000000 !important;
}
/* MAKE INPUT LABELS DARK AND CLEAR */

.stApp [data-testid="stWidgetLabel"] p,
.stApp [data-testid="stWidgetLabel"] label,
.stApp .stTextInput label,
.stApp .stNumberInput label,
.stApp .stTextArea label,
.stApp .stDateInput label,
.stApp [data-testid="stWidgetLabel"] * {
    color: #0F172A !important;
    -webkit-text-fill-color: #0F172A !important;
    opacity: 1 !important;
    font-weight: 700 !important;
    font-size: 16px !important;
}
/* SIDEBAR NAVIGATION HEADING */
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 800 !important;
    opacity: 1 !important;
    font-size: 17px !important;
}
</style>
""", unsafe_allow_html=True)



# Create Database Tables
create_tables()

# Sidebar Navigation
st.sidebar.title("🌟 SmartLife AI")
st.sidebar.write("Your Personal Assistant")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Study Planner",
        "Expense Tracker",
        "Habit Tracker",
        "AI Assistant",
        "Career Tracker",
        "Notes & Reminders"
    ]
)

# Main Header
st.title("🌟 SmartLife AI")
st.subheader("Manage Your Life Smartly!")

st.write(f"Welcome! You are viewing: **{menu}**")

# 1. DASHBOARD



if menu == "Dashboard":

    st.header("📊 SmartLife AI Dashboard")
    st.write("Your personal productivity overview.")

    study_tasks = get_study_tasks()
    expenses = get_expenses()
    notes = get_notes()

    total_hours = sum(task[4] for task in study_tasks)
    total_expenses = sum(row[2] for row in expenses)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📚 Study Tasks", len(study_tasks))
    col2.metric("⏰ Study Hours", total_hours)
    col3.metric("💰 Total Expenses", f"₹{total_expenses:.2f}")
    col4.metric("📝 Total Notes", len(notes))

    st.divider()

    # Expense Analysis
    st.subheader("💰 Expense Analysis")

    if expenses:

        category_totals = {}

        for expense in expenses:
            category = expense[3]
            amount = expense[2]

            category_totals[category] = (
                category_totals.get(category, 0) + amount
            )

        max_expense = max(category_totals.values())

        for category, amount in category_totals.items():

            percentage = amount / max_expense

            st.write(f"**{category} - ₹{amount:.2f}**")

            st.markdown(
                f"""
                <div style="background-color:#dddddd;
                            border-radius:10px;
                            height:18px;">
                    <div style="width:{percentage * 100}%;
                                background-color:#2196F3;
                                height:18px;
                                border-radius:10px;">
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("Add expenses to see your expense analysis.")

    st.divider()

    # Study Analysis
    st.subheader("📚 Study Analysis")

    if study_tasks:

        subject_hours = {}

        for task in study_tasks:
            subject = task[1]
            hours = task[4]

            subject_hours[subject] = (
                subject_hours.get(subject, 0) + hours
            )

        max_hours = max(subject_hours.values())

        for subject, hours in subject_hours.items():

            percentage = hours / max_hours

            st.write(f"**{subject} - {hours} hours**")

            st.markdown(
                f"""
                <div style="background-color:#dddddd;
                            border-radius:10px;
                            height:18px;">
                    <div style="width:{percentage * 100}%;
                                background-color:#16A34A;
                                height:18px;
                                border-radius:10px;">
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("Add study tasks to see your study analysis.")

    st.divider()

    # Recent Activities
    st.subheader("🕒 Recent Activities")

    st.write("📚 Recent Study Tasks")

    if study_tasks:
        for task in study_tasks[-5:]:
            st.write(f"• {task[1]} - {task[2]} ({task[4]} hours)")
    else:
        st.info("No study tasks yet.")

    st.write("💰 Recent Expenses")

    if expenses:
        for expense in expenses[-5:]:
            st.write(f"• {expense[1]} - ₹{expense[2]}")
    else:
        st.info("No expenses yet.")

# 2. STUDY PLANNER


elif menu == "Study Planner":

    from datetime import date

    st.header("📚 Study Planner")
    st.write("Plan and manage your daily study schedule.")

    st.subheader("➕ Add Study Task")

    subject = st.text_input("Enter Subject", key="new_subject")
    topic = st.text_input("Enter Topic", key="new_topic")
    study_date = st.date_input("Study Date", key="new_study_date")

    hours = st.number_input(
        "Study Hours",
        min_value=1,
        max_value=12,
        key="new_study_hours"
    )

    if st.button("Add Study Task"):

        if subject.strip() and topic.strip():

            add_study_task(subject, topic, study_date, hours)

            st.success("Study task saved successfully!")
            st.rerun()

        else:
            st.warning("Please enter subject and topic.")

    st.divider()

    st.subheader("📋 Your Saved Study Tasks")

    study_tasks = get_study_tasks()

    if study_tasks:

        for task in study_tasks:

            task_id = task[0]

            with st.container(border=True):

                st.write(f"📚 **Subject:** {task[1]}")
                st.write(f"📖 **Topic:** {task[2]}")
                st.write(f"📅 **Date:** {task[3]}")
                st.write(f"⏰ **Hours:** {task[4]}")

                col1, col2 = st.columns(2)

                with col1:

                    if st.button("✏️ Edit", key=f"edit_task_{task_id}"):
                        st.session_state[f"editing_task_{task_id}"] = True

                with col2:

                    if st.button("🗑️ Delete", key=f"delete_task_{task_id}"):

                        delete_study_task(task_id)
                        st.success("Study task deleted!")
                        st.rerun()

                if st.session_state.get(f"editing_task_{task_id}", False):

                    st.divider()

                    edit_subject = st.text_input(
                        "Edit Subject",
                        value=task[1],
                        key=f"subject_{task_id}"
                    )

                    edit_topic = st.text_input(
                        "Edit Topic",
                        value=task[2],
                        key=f"topic_{task_id}"
                    )

                    edit_date = st.date_input(
                        "Edit Date",
                        value=date.fromisoformat(task[3]),
                        key=f"date_{task_id}"
                    )

                    edit_hours = st.number_input(
                        "Edit Hours",
                        min_value=1,
                        max_value=12,
                        value=int(task[4]),
                        key=f"hours_{task_id}"
                    )

                    if st.button("💾 Update Task", key=f"update_task_{task_id}"):

                        if edit_subject.strip() and edit_topic.strip():

                            update_study_task(
                                task_id,
                                edit_subject,
                                edit_topic,
                                edit_date,
                                edit_hours
                            )

                            st.session_state[f"editing_task_{task_id}"] = False

                            st.success("Study task updated!")
                            st.rerun()

                        else:
                            st.warning("Please enter subject and topic.")

    else:
        st.info("No study tasks found. Add your first task!")


# 3. EXPENSE TRACKER

elif menu == "Expense Tracker":

    from datetime import date

    st.header("💰 Expense Tracker")
    st.write("Track and manage your daily expenses.")

    st.subheader("➕ Add New Expense")

    expense_name = st.text_input("Expense Name", key="new_expense_name")

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        key="new_expense_amount"
    )

    category = st.selectbox(
        "Category",
        ["Food", "Travel", "Education", "Shopping", "Other"],
        key="new_expense_category"
    )

    expense_date = st.date_input(
        "Expense Date",
        key="new_expense_date"
    )

    if st.button("Add Expense"):

        if expense_name.strip() and amount > 0:

            add_expense(
                expense_name,
                amount,
                category,
                expense_date
            )

            st.success("Expense saved successfully!")
            st.rerun()

        else:
            st.warning("Enter expense name and valid amount.")

    st.divider()

    st.subheader("📋 Your Saved Expenses")

    expenses = get_expenses()

    if expenses:

        total_expense = sum(row[2] for row in expenses)

        st.metric("💰 Total Spending", f"₹{total_expense:.2f}")

        for expense in expenses:

            expense_id = expense[0]

            with st.container(border=True):

                st.write(f"**Name:** {expense[1]}")
                st.write(f"**Amount:** ₹{expense[2]:.2f}")
                st.write(f"**Category:** {expense[3]}")
                st.write(f"**Date:** {expense[4]}")

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("✏️ Edit", key=f"edit_expense_{expense_id}"):
                        st.session_state[f"editing_expense_{expense_id}"] = True

                with col2:
                    if st.button("🗑️ Delete", key=f"delete_expense_{expense_id}"):

                        delete_expense(expense_id)
                        st.success("Expense deleted!")
                        st.rerun()

                if st.session_state.get(f"editing_expense_{expense_id}", False):

                    st.divider()

                    edit_name = st.text_input(
                        "Edit Name",
                        value=expense[1],
                        key=f"name_{expense_id}"
                    )

                    edit_amount = st.number_input(
                        "Edit Amount",
                        min_value=0.01,
                        value=float(expense[2]),
                        key=f"amount_{expense_id}"
                    )

                    categories = ["Food", "Travel", "Education", "Shopping", "Other"]

                    edit_category = st.selectbox(
                        "Edit Category",
                        categories,
                        index=categories.index(expense[3])
                        if expense[3] in categories else 4,
                        key=f"category_{expense_id}"
                    )

                    edit_date = st.date_input(
                        "Edit Date",
                        value=date.fromisoformat(expense[4]),
                        key=f"date_{expense_id}"
                    )

                    if st.button("💾 Update Expense", key=f"update_expense_{expense_id}"):

                        if edit_name.strip() and edit_amount > 0:

                            update_expense(
                                expense_id,
                                edit_name,
                                edit_amount,
                                edit_category,
                                edit_date
                            )

                            st.session_state[f"editing_expense_{expense_id}"] = False

                            st.success("Expense updated successfully!")
                            st.rerun()

                        else:
                            st.warning("Enter valid expense details.")

    else:
        st.info("No expenses found. Add your first expense!")

# 4. HABIT TRACKER

elif menu == "Habit Tracker":

    st.header("🎯 Habit Tracker")
    st.write("Build good habits every day!")

    today = st.date_input("Select Date")

    habits = [
        "📚 Study for 2 hours",
        "💧 Drink 8 glasses of water",
        "🏃 Exercise for 30 minutes",
        "📖 Read for 20 minutes",
        "😴 Sleep on time"
    ]

    saved_habits = dict(get_habits(today))

    st.subheader("Today's Habits")

    completed = 0

    for habit in habits:

        is_done = st.checkbox(
            habit,
            value=bool(saved_habits.get(habit, 0)),
            key=f"{habit}_{today}"
        )

        if is_done:
            completed += 1

        update_habit(habit, today, is_done)

    progress = completed / len(habits)

    st.divider()

    st.subheader("📊 Daily Progress")

    st.progress(progress)

    st.success(
        f"You completed {completed} out of {len(habits)} habits!"
    )

    st.metric(
        "Completion",
        f"{int(progress * 100)}%"
    )


# 5. AI ASSISTANT


elif menu == "AI Assistant":

    st.header("🤖 SmartLife AI Assistant")

    st.write("Your personal AI assistant powered by Google Gemini!")

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Welcome message
    if not st.session_state.chat_history:
        st.info("👋 Hello! Ask me anything about studies, coding, career, or daily life.")

    # Display previous messages
    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_prompt = st.chat_input("Ask SmartLife AI anything...")

    if user_prompt:

        # Save user message
        st.session_state.chat_history.append({
            "role": "user",
            "content": user_prompt
        })

        # Display user message
        with st.chat_message("user"):
            st.markdown(user_prompt)

        # Generate Gemini response
        with st.chat_message("assistant"):

            with st.spinner("🤖 Gemini is thinking..."):

                answer = generate_ai_response(user_prompt)

                st.markdown(answer)

        # Save assistant response
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    # Clear Chat Button
    if st.button("🗑️ Clear Chat"):

        st.session_state.chat_history = []
        st.rerun()

# 6. CAREER TRACKER

elif menu == "Career Tracker":

    st.header("🚀 Career Tracker")
    st.write("Track your career goals and skills.")

    st.subheader("My Career Goal")

    careers = [
        "AI Engineer",
        "Data Scientist",
        "Data Analyst",
        "Software Developer",
        "Data Engineer"
    ]

    saved_data = get_career_progress()

    saved_career = saved_data[0][0] if saved_data else "AI Engineer"

    career = st.selectbox(
        "Choose your career goal",
        careers,
        index=careers.index(saved_career)
        if saved_career in careers else 0
    )

    st.write("Selected Career:", career)

    st.divider()

    st.subheader("📊 Skill Progress")

    skills = [
        "Python",
        "Java",
        "DSA",
        "SQL",
        "Machine Learning"
    ]

    saved_progress = {
        row[1]: row[2] for row in saved_data
    }

    total_progress = 0

    for skill in skills:

        progress = st.slider(
            f"{skill} Knowledge (%)",
            0,
            100,
            saved_progress.get(skill, 0),
            key=f"career_{skill}"
        )

        st.progress(progress / 100)

        total_progress += progress

        update_career_progress(
            career,
            skill,
            progress
        )

    average_progress = total_progress / len(skills)

    st.divider()

    st.metric(
        "Overall Skill Progress",
        f"{average_progress:.1f}%"
    )

    st.success(
        "Keep learning and improving your skills!"
    )


# 7. NOTES AND REMINDERS



elif menu == "Notes & Reminders":

    from datetime import date

    st.header("📝 Notes & Reminders")

    st.subheader("➕ Create a Note")

    title = st.text_input("Note Title", key="new_title")
    note = st.text_area("Write your note here", key="new_note")
    reminder_date = st.date_input("Reminder Date", key="new_date")

    if st.button("Save Note"):

        if title.strip() and note.strip():

            add_note(title, note, reminder_date)

            st.success("Note saved successfully!")
            st.rerun()

        else:
            st.warning("Please enter title and note.")

    st.divider()

    st.subheader("📒 Your Saved Notes")

    notes = get_notes()

    if notes:

        for saved_note in notes:

            note_id = saved_note[0]

            with st.container(border=True):

                st.write(f"### 📝 {saved_note[1]}")
                st.write(saved_note[2])
                st.caption(f"📅 Reminder: {saved_note[3]}")

                col1, col2 = st.columns(2)

                with col1:

                    if st.button("✏️ Edit", key=f"edit_{note_id}"):

                        st.session_state[f"editing_{note_id}"] = True

                with col2:

                    if st.button("🗑️ Delete", key=f"delete_{note_id}"):

                        delete_note(note_id)
                        st.success("Note deleted!")
                        st.rerun()

                if st.session_state.get(f"editing_{note_id}", False):

                    st.divider()

                    edit_title = st.text_input(
                        "Edit Title",
                        value=saved_note[1],
                        key=f"title_{note_id}"
                    )

                    edit_note = st.text_area(
                        "Edit Note",
                        value=saved_note[2],
                        key=f"note_{note_id}"
                    )

                    edit_date = st.date_input(
                        "Edit Reminder Date",
                        value=date.fromisoformat(saved_note[3]),
                        key=f"date_{note_id}"
                    )

                    if st.button("💾 Update Note", key=f"update_{note_id}"):

                        if edit_title.strip() and edit_note.strip():

                            update_note(
                                note_id,
                                edit_title,
                                edit_note,
                                edit_date
                            )

                            st.session_state[f"editing_{note_id}"] = False

                            st.success("Note updated successfully!")
                            st.rerun()

                        else:
                            st.warning("Title and note cannot be empty.")

    else:
        st.info("No notes found. Create your first note!")
