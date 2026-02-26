
This repository houses the backend services powering the Healthcare application. It is built with **Django** and provides RESTful APIs for managing patients, appointments, medical records, and billing.

---

##  Why this project exists

The backend is responsible for all business logic and data storage in the Healthcare platform. It powers:

- Patient registration and profile management
- Appointment scheduling and tracking
- Clinical data and medical record storage
- Billing, payments, and insurance claims
- Administrative dashboards and reporting

The service is designed to be scalable, secure, and easy to extend with additional modules.

---

##  Repository structure

```
healthcare/                          # project root
├── healthcare_backend/              # Django project package
│   ├── healthcare_backend/          # project configuration (settings, urls, wsgi, asgi)
│   ├── core/                        # primary application (models, views, api, admin)
│   │   ├── migrations/              # database migrations
│   │   ├── models.py
│   │   ├── serializers.py           # DRF serializers for API
│   │   ├── views.py
│   │   ├── views_api.py             # DRF viewsets
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── apps.py
│   ├── manage.py
│   └── requirements.txt             # pinned Python dependencies for the project
├── requirements.txt                 # global/development dependencies
├── .env.example                     # sample environment variables
└── README.md                        # this file
```

> 🔧 Most of the heavy lifting lives under `healthcare_backend/`; `core` is the default app but additional apps should be created for new domains.

---

##  Getting started (developer setup)

These instructions assume you are on **Windows** (PowerShell) but analogous commands work on macOS/Linux.

1. **Clone the repository**
   ```powershell
   git clone <repo-url> healthcare
   cd healthcare\healthcare_backend
   ```
2. **Create a virtual environment**
   ```powershell
   python -m venv venv
   # PowerShell users may have to bypass execution policy:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   venv\Scripts\Activate.ps1       # use activate.bat in CMD
   ```
3. **Install dependencies**
   ```powershell
   pip install --upgrade pip
   pip install -r ..\requirements.txt
   ```
4. **Configure environment variables**
   - Copy `.env.example` to `.env` and fill in real values (secret key, debug flag, database URL, etc.).
   - Example using SQLite (default):
     ```env
     DJANGO_SECRET_KEY=your-secret
     DJANGO_DEBUG=True
     ```
   - For PostgreSQL or other databases, set `DATABASE_URL` accordingly.
5. **Run migrations**
   ```powershell
   python manage.py migrate
   ```
6. **Create a superuser (for admin access)**
   ```powershell
   python manage.py createsuperuser
   ```
7. **Start the development server**
   ```powershell
   python manage.py runserver
   ```
   - API root: <http://127.0.0.1:8000/api/>
   - Admin panel: <http://127.0.0.1:8000/admin/>

---

##  Environment configuration

The project reads sensitive settings from environment variables. Recommended variables:

```env
DJANGO_SECRET_KEY=<strong-random-string>
DJANGO_DEBUG=False          # set False in production
DATABASE_URL=postgresql://user:pass@host:port/dbname
```

Use a `.env` file during development (ignore it in Git) and a secure storage mechanism in production.

---

##  API overview

Django REST Framework powers the HTTP API. Current endpoints:

| Path                  | Description                 |
|-----------------------|-----------------------------|
| `/api/patients/`      | CRUD operations on patients |

The API supports JSON input/output. Authentication/permissions should be added as needed.

---

## 📈 Deployment

The service can be deployed using any WSGI/ASGI server (Gunicorn, Daphne) behind a reverse proxy. Example Dockerfile or CI/CD pipeline is outside the scope of this doc but may be added later.

Typical production steps:

1. Build a Python image with dependencies.
2. Collect static files: `python manage.py collectstatic`.
3. Apply migrations.
4. Run the WSGI server.
5. Secure with HTTPS, configure allowed hosts, set `DEBUG=False`.

---





