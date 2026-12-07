
# 🌟 SmartLife AI – Your Personal Productivity Assistant

SmartLife AI is a personal productivity web application built using Python and Streamlit. It helps users manage their daily activities, studies, expenses, habits, notes, and career goals in one place.

## 🚀 Features

### 1. 📊 Dashboard
- View study tasks and total study hours.
- Track total expenses.
- View notes and recent activities.
- Visual progress and expense analysis.

### 2. 📚 Study Planner
- Add study tasks.
- Set subjects, topics, dates, and study hours.
- Edit and delete study tasks.

### 3. 💰 Expense Tracker
- Record daily expenses.
- Categorize expenses.
- Calculate total spending.
- Edit and delete expenses.

### 4. 🎯 Habit Tracker
- Track daily habits.
- Mark completed habits.
- Monitor daily completion percentage.
- Save habit progress using SQLite.

### 5. 🤖 AI Assistant
- Powered by Google Gemini API.
- Ask questions and receive AI-generated answers.
- Get help with studies, coding, and career guidance.
- Chat history support.

### 6. 🚀 Career Tracker
- Set career goals.
- Track skills such as Python, Java, DSA, SQL, and Machine Learning.
- Monitor skill progress.

### 7. 📝 Notes & Reminders
- Create personal notes.
- Set reminder dates.
- Edit and delete notes.
- View today, upcoming, and overdue reminders.

## 🛠️ Technologies Used

- Python
- Streamlit
- SQLite
- Google Gemini API
- HTML
- CSS

## 📁 Project Structure

```text
SmartLife-AI/
│
├── app.py
├── test_gemini.py
├── .env
├── .gitignore
├── README.md
│
├── utils/
│   ├── database.py
│   └── ai_assistant.py
│
├── assets/
├── pages/
└── requirements.txt
```

## ⚙️ Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/pranaligunjal2007/SmartLife-AI.git
```

### Step 2: Open project folder

```bash
cd SmartLife-AI
```

### Step 3: Create virtual environment

```bash
python -m venv venv
```

### Step 4: Activate environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure Gemini API Key

Create a `.env` file in the main project folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your API key to GitHub.

### Step 7: Run the application

```bash
python -m streamlit run app.py
```

## 🎯 Project Objective

The main objective of SmartLife AI is to improve productivity by providing a single platform for managing daily tasks, learning activities, expenses, habits, and career development with the support of Artificial Intelligence.

## 👩‍💻 Developed By

Pranali Gunjal

AI & Data Science Engineering Student
