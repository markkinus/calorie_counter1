# Calorie Counter

A web-based calorie tracking application built with Django and PostgreSQL. It allows users to record their daily food intake, monitor calories consumed, and manage food entries through a simple dashboard.

## Features

- **Add Food Entries:** Record food names and their calorie counts.
- **View Food Entries:** Display food entries recorded for the current day.
- **Update Food Entries:** Edit existing food records.
- **Delete Food Entries:** Remove individual food records.
- **Daily Calorie Total:** Automatically calculate the total calories consumed each day.
- **Reset Daily Entries:** Clear all food entries recorded for the current day.
- **Input Validation:** Validate food names and calorie values to prevent invalid submissions.

## Technologies Used

- Python
- Django
- PostgreSQL
- HTML5
- CSS3
- Tailwind CSS
- Git and GitHub


## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/markkinus/calorie_counter1.git
```

### 2. Navigate into the project

```bash
cd calorie_counter
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the database

Configure PostgreSQL credentials and database settings in your environment variables and Django settings.

### 7. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/dashboard/

## Usage

1. Open the dashboard.
2. Enter a food name and its calorie count.
3. Add the food entry.
4. View your recorded food entries and daily calorie total.
5. Update or delete entries when necessary.
6. Use the reset option to clear the day's entries.

## 9. License — MIT License

This project is licensed under the [MIT License](LICENSE).


