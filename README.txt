PERSONAL EXPENSE & CLAIM TRACKER
=================================

This app stores your expenses in expenses.xlsx. The first time it runs, it creates
that workbook and adds five realistic sample Singapore expenses for testing.

IMPORTANT FOLDER
C:\pythoncourse\apps\01-ExpenseTracker

Follow these steps in order.

1. SWITCH ON YOUR EXISTING VIRTUAL ENVIRONMENT FIRST.
   Open Command Prompt. Type exactly:
   activate
   Check that (venv_py312) appears at the start of the command line.
   Do not install or run anything until you see (venv_py312).
   The virtual environment stays separate from the app folder.

2. SAVE THE ZIP FILE.
   Save expense_tracker.zip into:
   C:\pythoncourse\apps\01-ExpenseTracker

3. UNZIP THE APP.
   In File Explorer, open:
   C:\pythoncourse\apps\01-ExpenseTracker
   Right-click expense_tracker.zip and choose Extract All.
   Set the extraction destination to:
   C:\pythoncourse\apps\01-ExpenseTracker
   The files app.py, requirements.txt and README.txt should be directly inside
   C:\pythoncourse\apps\01-ExpenseTracker

4. OPEN THE APP FOLDER.
   Open this exact folder in VS Code:
   C:\pythoncourse\apps\01-ExpenseTracker

5. OPEN COMMAND PROMPT IN THE APP FOLDER.
   Make sure (venv_py312) still appears at the start of the line.
   Type:
   cd /d "C:\pythoncourse\apps\01-ExpenseTracker"

6. INSTALL THE APP PACKAGES INSIDE venv_py312.
   Check again that (venv_py312) appears at the start of the line.
   Type:
   python -m pip install -r requirements.txt

7. RUN THE APP.
   In the same Command Prompt, type:
   python -m streamlit run app.py

8. VIEW THE APP IN YOUR BROWSER.
   Streamlit normally opens the app automatically. If it does not, open your
   browser and visit:
   http://localhost:8501

USING THE APP
-------------
- Add an expense in the left column and select Add expense.
- The right column shows Total Spent and Total by Category.
- Edit the table cells directly, including the Claimed checkbox.
- Use the table's row menu to delete an entry, or add a row if needed.
- Changes are saved to expenses.xlsx in:
  C:\pythoncourse\apps\01-ExpenseTracker

The workbook is created automatically the first time the app runs. Do not
delete expenses.xlsx if you want to keep your saved expenses.
