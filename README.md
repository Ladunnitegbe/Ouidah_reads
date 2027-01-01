# Ouidah Reads

Ouidah Reads is a simple library management application built to help library members view available books and borrow them.

The application also allows the librarian to manage books, members, and loan records through the Django administration panel.

## Project Features

- View a list of books in the library.
- See book titles, authors, and availability status.
- Borrow available books.
- Prevent members from borrowing books that are already on loan.
- Manage books, members, and loan records through Django Admin.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Ladunnitegbe/Ouidah_reads.git
cd Ouidah_reads
```

### 2. Set Up the Django Backend

Navigate to the backend folder:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install Django:

```bash
pip install django
```

Run database migrations:

```bash
python manage.py migrate
```

Start the Django development server:

```bash
python manage.py runserver
```

The backend will run at:

`http://127.0.0.1:8000/`

### 3. Set Up the React Frontend

Open a second terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

The frontend will run at:

`http://localhost:5173/`

### 4. Access the Application

Open `http://localhost:5173/` in your browser to view Ouidah Reads.

To access the Django administration panel, visit:

`http://127.0.0.1:8000/admin/`

You will need a Django superuser account to log in. Create one using:

```bash
python manage.py createsuperuser
```

## AI Assistance and Development

AI tools were used during development to support understanding, implementation, debugging, and testing.

### Examples of AI Prompts Used

1. Help me create Django models for a library application with Book, Member, and Loan models.
2. Help me create a Django endpoint that returns a list of books in JSON format.
3. Help me implement a borrowing endpoint that checks whether a book is available before creating a loan.
4. Explain how to connect a React frontend to a Django backend using fetch.
5. Help me write a Django automated test to check that an unavailable book cannot be borrowed.

### What AI Got Wrong and What Was Corrected

AI assistance required review and correction during development. The project was checked against the assessment requirements to ensure that only the requested functionality was implemented.

The following decisions were made:

- Django REST Framework was not used because the assessment required plain Django function-based views and JsonResponse.
- The borrowing endpoint was checked to ensure that it returned the correct HTTP status codes for successful borrowing, unavailable books, missing members, and missing books.
- The automated test was deliberately modified to expect an incorrect status code. The test failed as expected, confirming that it could detect errors. The correct expected status code was then restored.

All AI-generated suggestions were reviewed and tested before being included in the application.


## Project Structure

```text
Ouidah_reads/
├── backend/
│   ├── config/
│   ├── library/
│   └── manage.py
│
└── frontend/
    ├── src/
    ├── public/
    ├── package.json
    └── vite.config.js
```

## Repository

GitHub: https://github.com/Ladunnitegbe/Ouidah_reads

## Application Demo Video

The video below demonstrates the Ouidah Reads application, including its frontend and backend functionality.

**Demo video:** [https://www.awesomescreenshot.com/video/59577787?key=a7e281fed56df6cb47375e947ba408a5]

The demonstration covers:

- **Frontend:** Displaying books, authors, availability status, and borrowing available books.
- **Backend:** Django Admin showing books, members and loan records.
- **API testing:** Demonstrating successful borrowing and the validation responses when a book is unavailable or an invalid member or book ID is supplied.