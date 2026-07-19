# RoadCare AI

RoadCare AI is an AI-assisted municipal road maintenance platform. This first module delivers the production foundation, role-based authentication, citizen complaint reporting, GPS-assisted intake, image upload, complaint tracking, queued email notifications, database schema, and automated tests.

## Module 1 Objective

Build the runnable application core that later AI, admin, engineer, analytics, and reporting modules can extend safely.

## Folder Structure

- `app/`: Flask application package containing blueprints, forms, models, and extension wiring.
- `analytics/`: Reserved for later predictive analytics and dashboard computation modules.
- `data/`: Local development database and future datasets.
- `database/`: SQL schema scripts for MySQL deployment.
- `docs/`: Module notes and project documentation artifacts.
- `logs/`: Application logs created at runtime.
- `migrations/`: Reserved for migration scripts once Flask-Migrate is introduced in the next data module.
- `notifications/`: Reserved for email templates and outbound delivery jobs.
- `reports/`: Generated exports and PDF reports.
- `routes/`: Legacy compatibility directory retained for future integration if needed.
- `scripts/`: Operational setup helpers such as database initialization and demo seeding.
- `services/`: Business logic that keeps route handlers thin.
- `static/`: CSS, JavaScript, and image assets.
- `templates/`: Jinja templates for citizen-facing pages.
- `tests/`: Pytest coverage for auth and complaint flows.
- `trained_models/`: Reserved for YOLO model weights in the AI module.
- `uploads/`: Complaint image storage.
- `utils/`: Reusable helpers and decorators.

## Key Files

- `app.py`: Flask entry point for local execution.
- `config.py`: Environment-aware application configuration.
- `database/schema.sql`: MySQL schema for the first module entities.
- `scripts/init_db.py`: Creates local database tables from SQLAlchemy models.
- `scripts/seed_demo.py`: Seeds a demo citizen account.
- `tests/test_auth.py`: Authentication test coverage.
- `tests/test_complaints.py`: Complaint submission and API test coverage.
- `requirements.txt`: Python dependencies.
- `data.yaml`: Road damage class metadata for the later YOLO module.

## Installation

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python scripts/init_db.py
python app.py
```

## Testing

```powershell
pytest
```

## Current Scope

Implemented now:

- Citizen registration, login, logout, profile updates
- Forgot password token generation and password reset flow
- Citizen dashboard and complaint history
- Complaint submission with GPS coordinates and image upload
- Duplicate confidence estimation using geo-radius matching
- Severity and initial priority calculation
- Email notification queue persistence
- REST endpoints for complaint list and dashboard stats

Planned for next modules:

- Admin dashboard and engineer workflow
- YOLOv8 damage detection pipeline
- Advanced priority engine, reports, maps, analytics, and predictive maintenance
