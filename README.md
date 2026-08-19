# Project Name

A Django 5.2-based backend application built with Django REST Framework and designed for scalable, asynchronous processing. The system supports background task execution using Celery, including email delivery, large CSV imports, scheduled jobs, and other long-running operations.

## Features

* RESTful APIs built with Django REST Framework
* Asynchronous task processing with Celery
* Scheduled tasks with Celery Beat
* Large CSV file import processing
* Background email sending
* PostgreSQL database
* Fully Dockerized environment
* Nginx reverse proxy
* Daphne ASGI server
* Environment-based configuration
* Scalable microservice-style deployment

## Architecture

```text
                    ┌─────────────┐
                    │    Nginx    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Daphne    │
                    │ Django API  │
                    └──────┬──────┘
                           │
            ┌──────────────┼──────────────┐
            ▼                             ▼
    ┌─────────────┐               ┌─────────────┐
    │ PostgreSQL  │               │   Celery    │
    │  Database   │               │   Worker    │
    └─────────────┘               └──────┬──────┘
                                          │
                                          ▼
                                  ┌─────────────┐
                                  │ Celery Beat │
                                  │ Scheduler   │
                                  └─────────────┘
```

## Technology Stack

| Component        | Technology            |
| ---------------- | --------------------- |
| Backend          | Django 5.2            |
| API Framework    | Django REST Framework |
| Database         | PostgreSQL            |
| Background Tasks | Celery                |
| Task Scheduler   | Celery Beat           |
| ASGI Server      | Daphne                |
| Reverse Proxy    | Nginx                 |
| Containerization | Docker                |
| Orchestration    | Docker Compose        |

## Background Tasks

The application uses Celery to process long-running tasks outside the request-response cycle.

Examples include:

* Sending emails
* Importing large CSV files
* Scheduled maintenance tasks
* Data synchronization
* Report generation
* Other resource-intensive operations

This approach improves API responsiveness and overall system scalability.

## Prerequisites

Before running the project, ensure the following are installed:

* Docker
* Docker Compose

No local Python installation is required when using Docker.

## Environment Configuration

Create a `.env` file in the project root:

```env
DEBUG=False

SECRET_KEY=your-secret-key

POSTGRES_DB=app_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

DB_HOST=postgres
DB_PORT=5432

ALLOWED_HOSTS=localhost,127.0.0.1

EMAIL_HOST=
EMAIL_PORT=
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
```

## Running the Application

Build and start all services:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up -d
```

Stop all services:

```bash
docker compose down
```

## Services

The Docker Compose configuration includes:

| Service     | Description           |
| ----------- | --------------------- |
| nginx       | Reverse proxy         |
| web         | Django application    |
| postgres    | PostgreSQL database   |
| celery      | Celery worker         |
| celery-beat | Scheduled task runner |

## Database Migrations

Run migrations inside the Django container:

```bash
docker compose exec web python manage.py migrate
```

Create a superuser:

```bash
docker compose exec web python manage.py createsuperuser
```

## API Documentation

API endpoints are exposed through Django REST Framework.

Example:

```text
/api/
/api/v1/
```

If Swagger or ReDoc is enabled:

```text
/api/schema/
/api/docs/
/api/redoc/
```

## CSV Import Workflow

Large CSV files are processed asynchronously:

1. User uploads a CSV file.
2. Django creates an import task.
3. Celery processes the file in the background.
4. Data is validated and stored in PostgreSQL.
5. Import status can be tracked through the API.

This prevents request timeouts and improves user experience.

## Email Processing

Emails are sent asynchronously through Celery workers.

Benefits:

* Faster API responses
* Reliable email delivery
* Retry mechanisms for failures
* Reduced server load

## Project Structure

```text
project/
│
├── apps/
│   ├── users/
│   ├── imports/
│   ├── notifications/
│   └── ...
│
├── config/
│   ├── settings/
│   ├── urls.py
│   ├── asgi.py
│   └── celery.py
│
├── nginx/
│
├── docker/
│
├── requirements/
│
├── media/
├── static/
│
├── docker-compose.yml
├── Dockerfile
├── manage.py
└── README.md
```

## Monitoring Celery

Check worker logs:

```bash
docker compose logs -f celery
```

Check scheduler logs:

```bash
docker compose logs -f celery-beat
```

## Testing

Run tests:

```bash
docker compose exec web python manage.py test
```

Run a specific app's tests:

```bash
docker compose exec web python manage.py test app_name
```

## Deployment

The application is production-ready and designed to run behind Nginx with:

* Daphne ASGI server
* PostgreSQL database
* Dedicated Celery workers
* Celery Beat scheduler
* Docker Compose orchestration

Deployment can be performed on:

* VPS servers
* Cloud virtual machines
* Kubernetes environments
* Container platforms

## Contributing

1. Create a feature branch.
2. Commit your changes.
3. Write tests where applicable.
4. Open a pull request.

## License

Specify your license here.

## Authors

Developed and maintained by the project team.
