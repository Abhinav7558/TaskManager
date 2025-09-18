# TaskManager

A simple **Task Management Application** built with **Django** and **Django REST Framework**.

## Functionalities
- Users can mark tasks as **Completed** and can submit a **Completion Report** and **Worked Hours**.
- Admins can assign tasks to their users and view completion reports.
- SuperAdmins can manage admins, users, and all tasks across the system.

## API Endpoints
- `POST /api/token/` – Obtain JWT access & refresh tokens.
- `POST /api/token/refresh/` – Refresh access token.
- `GET /tasks/` – Fetch all tasks assigned to the authenticated user.
- `PUT /tasks/{id}/` – Update task status to Completed with completion report and worked hours.
- `GET /tasks/{id}/report/` – View completion report & worked hours (Admins & SuperAdmins only).

## How to Run
1. Clone the repository and navigate into the project folder.
2. Create a virtual environment, activate it and install required dependencies.

   ```bash
   git clone <repo-url>
   cd TaskManager
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```
6. Access the application:
   - Swagger Docs: http://localhost:8000/swagger/
   - Custom Admin Panel: http://localhost:8000/admin-panel/