Django REST Healthcare Backend

A secure and scalable healthcare backend built using Django and Django REST Framework (DRF).
The system provides JWT-based authentication and RESTful APIs for managing patients and doctors, following industry best practices.

 Features
 Django REST Framework (DRF)
 JWT Authentication using djangorestframework-simplejwt
 Secure user login
 Doctor management APIs
 Patient management APIs
 PostgreSQL database support
 Environment-based configuration
 Clean project structure (production-ready)

🛠 Tech Stack

Backend: Python, Django
API: Django REST Framework
Authentication: JWT (SimpleJWT)
Database: PostgreSQL (SQLite for local testing)
Environment Management: python-dotenv

📂 Project Structure
healthcare-backend/
│
├── core/                     # Application logic
│   ├── models.py             # Database models
│   ├── serializers.py        # DRF serializers
│   ├── views.py              # API views
│   ├── urls.py               # App routes
│   └── migrations/
│
├── healthcare_backend/       # Project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
