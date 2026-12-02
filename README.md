
# Student Management System

A Student Management System developed using Python and Flask for the Software Construction and Development (SCAD) lab.

## Features

- Add, view, update and delete student records.
- Validate student names and marks (0–100).
- Calculate student grades (A, B, C, D and F).
- REST API using GET, POST, PUT and DELETE methods.
- Sequential, Threading and Asyncio processing modes.
- Unit testing using Python unittest.
- Automated testing using GitHub Actions.

## Project Structure

- `app.py` – Main Flask application.
- `config.py` – Application configuration and constants.
- `models/` – Student data model.
- `routes/` – Flask API routes.
- `services/` – Business logic, grade calculation and processing.
- `storage/` – Temporary student record storage.
- `templates/` – Homepage HTML.
- `static/` – CSS styling.
- `tests/` – Unit tests.
- `.github/workflows/` – GitHub Actions CI workflow.

## Requirements

- Python 3.12 or compatible version
- Flask

## Installation

1. Clone the repository:

   `git clone https://github.com/Muneeb111-Software/SCAD-Student-Management-System.git`

2. Open the project folder:

   `cd SCAD-Student-Management-System`

3. Create a virtual environment:

   `python -m venv .venv`

4. Activate the environment on Windows:

   `.venv\Scripts\activate`

5. Install dependencies:

   `pip install -r requirements.txt`

## Run the Application

Start the Flask application:

`python app.py`

Open the homepage:

`http://127.0.0.1:5000/`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/students` | View students |
| POST | `/students` | Add a student |
| PUT | `/students/<id>` | Update a student |
| DELETE | `/students/<id>` | Delete a student |

## Concurrent Processing

The application supports three processing modes:

- Sequential: Executes jobs one after another.
- Threading: Executes jobs using multiple threads.
- Asyncio: Executes jobs asynchronously.

Example URLs:

- `/process?mode=sequential`
- `/process?mode=threading`
- `/process?mode=asyncio`

## Run Unit Tests

Execute the following command:

`python -m unittest tests.test_grades -v`

## Continuous Integration

GitHub Actions automatically runs unit tests when code is pushed to the configured branches or a pull request is created.

## GitHub Repository

https://github.com/Muneeb111-Software/SCAD-Student-Management-System
