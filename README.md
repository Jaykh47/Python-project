# Student Expense Tracker

A simple web app built with Flask and SQLite that lets students log, categorize, filter, and delete their expenses.

## Features

- **Add expenses** — record an amount, category, date, and optional note
- **Filter by category or month** — narrow down the list using the dropdown filters
- **Category totals** — see a per-category spending breakdown that updates with the active month filter
- **Grand total** — running sum of all expenses (respects the month filter)
- **Delete expenses** — remove any entry with a single click

## Categories

Food · Transport · Books · Entertainment · Clothing · Health · Other

## Project Structure

```
expense_tracker/
├── app.py              # Flask application (routes, DB logic)
├── expenses.db         # SQLite database (auto-created on first run)
├── requirements.txt    # Python dependencies
├── static/
│   └── style.css       # Stylesheet
└── templates/
    └── index.html      # Main page template
```

## Requirements

- Python 3.8+
- Flask 2.3+

## Setup & Run

1. **Clone / download** the project.

2. **Create and activate a virtual environment** (recommended):

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**:

   ```bash
   python app.py
   ```

5. Open your browser and go to **http://127.0.0.1:5000**.

The SQLite database (`expenses.db`) is created automatically on first run — no extra setup needed.

## Usage

| Action | How |
|--------|-----|
| Add an expense | Fill in the form at the top of the page and click **Add Expense** |
| Filter by category | Select a category from the **Category** dropdown and click **Filter** |
| Filter by month | Select a month from the **Month** dropdown and click **Filter** |
| Clear filters | Select the blank option in both dropdowns and click **Filter** |
| Delete an expense | Click the **Delete** button next to any expense row |

## License

MIT
