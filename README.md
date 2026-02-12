# Smart Road Issue Reporting & Tracking System

A full-stack web application to report and track civic infrastructure problems in India such as potholes, garbage, and broken streetlights.

## Features

### Citizen Features
- User registration and login
- Submit complaints with image upload
- Select issue category (Pothole, Garbage, Streetlight, etc.)
- Add detailed description
- Provide location (manual or auto-detected)
- Track complaint status (Pending → In Progress → Resolved)

### Admin Features
- Secure admin login
- View all complaints
- Filter by category/location/status
- Update complaint status
- View analytics dashboard (total complaints, category-wise count, status distribution)

## Tech Stack
- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python Flask
- **Database**: SQLite
- **Authentication**: Flask-Login with Bcrypt
- **Architecture**: OOP principles, modular structure

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python run.py
   ```

5. Access the application at `http://localhost:5000`

## Default Admin Credentials
- **Email**: admin@roadissues.com
- **Password**: admin123

## Project Structure
```
priyanka/
├── app/
│   ├── __init__.py
│   ├── models/
│   │   ├── user.py
│   │   └── complaint.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── citizen.py
│   │   └── admin.py
│   ├── services/
│   │   ├── complaint_service.py
│   │   └── file_service.py
│   └── templates/
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       ├── citizen_dashboard.html
│       └── admin_dashboard.html
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
├── config.py
├── requirements.txt
└── run.py
```

## License
MIT License
