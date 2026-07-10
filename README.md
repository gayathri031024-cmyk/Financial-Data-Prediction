# Financial Data Prediction

A Django web application for predicting stock/financial data trends using
**Linear Regression** and **LSTM (Long Short-Term Memory)** neural network models.

## Features

- User registration/login and Admin login (separate portals)
- Admin can register and activate users
- Users can upload/view a dataset (Tesla stock data included)
- Run financial predictions using:
  - Linear Regression (`users/linear_regression/linear_regression.py`)
  - LSTM deep learning model (`users/lstm/lstm.py`)

## Tech Stack

- **Backend:** Django 2.2 (Python)
- **ML/DL:** scikit-learn, TensorFlow/Keras, pandas, numpy, matplotlib, seaborn
- **Database:** SQLite (default, included as `db.sqlite3`)
- **Frontend:** HTML/CSS templates (Bootstrap-based theme in `assets/`)

---

## Running the Project in VS Code

### 1. Prerequisites

- **Python 3.7 or 3.9** installed (this project was built with these versions —
  newer Python 3.11+ may have compatibility issues with the pinned package versions).
- **VS Code** installed
- **Git** installed
- The **Python extension** for VS Code (Microsoft) — install from the Extensions panel (`Ctrl+Shift+X` → search "Python")

### 2. Clone the Repository

Open a terminal (or VS Code's integrated terminal: `` Ctrl+` ``) and run:

```bash
git clone <your-github-repo-url>
cd FinancialDataPrediction
```

Then open the folder in VS Code:

```bash
code .
```

### 3. Create a Virtual Environment

It's best practice to isolate dependencies in a virtual environment.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

In VS Code, once the venv is created, select it as your interpreter:
`Ctrl+Shift+P` → **Python: Select Interpreter** → choose the one inside `venv`.

### 4. Install Dependencies

All required packages are listed in `pkgs.txt`. Install them with:

```bash
pip install -r pkgs.txt
```

> **Note:** This file pins older versions (e.g. Django 2.2, TensorFlow 2.7,
> pandas 0.24.2) that were current when the project was built. If you hit
> installation errors on a newer Python version, either install Python 3.9
> in a separate venv, or update the problematic version pins in `pkgs.txt`
> to versions compatible with your Python install.

### 5. Apply Django Migrations

This sets up the database tables (SQLite database `db.sqlite3` is already
included, but running migrations ensures your schema is up to date):

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. (Optional) Create a Superuser

To access Django's built-in admin panel at `/admin/`:

```bash
python manage.py createsuperuser
```

### 7. Run the Development Server

```bash
python manage.py runserver
```

By default this starts the server at:

```
http://127.0.0.1:8000/
```

Open that URL in your browser to see the application homepage.

### 8. Application Routes

| URL | Description |
|---|---|
| `/` or `/index/` | Home page |
| `/AdminLogin/` | Admin login |
| `/UserLogin/` | User login |
| `/UserRegister/` | User registration |
| `/UserHome/` | User dashboard (after login) |
| `/Dataset/` | View dataset |
| `/user_machine_learning/` | Run Linear Regression prediction |
| `/lstm/` | Run LSTM prediction |
| `/admin/` | Django built-in admin panel |

---

## Running/Debugging in VS Code (Recommended Setup)

1. Open the Command Palette (`Ctrl+Shift+P`) → **Python: Select Interpreter** → pick your `venv`.
2. Create a `.vscode/launch.json` file (VS Code will offer to generate one) with this configuration for one-click debugging:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Django: runserver",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/manage.py",
      "args": ["runserver"],
      "django": true,
      "justMyCode": true
    }
  ]
}
```

3. Press `F5` to run the server with the debugger attached (breakpoints supported).

---

## Project Structure

```
FinancialDataPrediction/
├── manage.py                     # Django management entry point
├── pkgs.txt                      # Python dependencies
├── db.sqlite3                    # SQLite database
├── FinancialDataPrediction/      # Project settings (settings.py, urls.py, wsgi.py)
├── users/                        # User app (login, register, predictions)
│   ├── linear_regression/        # Linear regression model + dataset
│   └── lstm/                     # LSTM model + dataset
├── admins/                       # Admin app (login, manage users)
├── assets/                       # Static files (CSS/JS/images) + HTML templates
└── media/                        # Uploaded datasets
```

## Common Issues

- **`ModuleNotFoundError: No module named 'django'`** — your virtual environment
  isn't activated, or dependencies weren't installed. Re-run step 3 and 4.
- **TensorFlow install fails** — TensorFlow 2.7 requires Python ≤3.9. Use a
  matching Python version in your virtual environment.
- **Port already in use** — run on a different port:
  `python manage.py runserver 8080`