```markdown
# T's Showcase - DevOps Portfolio Project

This is a simple Flask-based image showcase app with Docker and Postgres. Users can upload images, view them in a gallery, and delete them.

---

## Project Structure
```

T-SHOWCASE---DEVOPSPROJECT1/
├── Dockerfile
├── docker-compose.yaml
├── app/
│ └── frontend/
│ ├── app.py
│ ├── requirements.txt
│ ├── templates/
│ └── uploads/
└── venv/

````

- `Dockerfile` – builds the Flask app container
- `docker-compose.yaml` – defines the Flask app and Postgres services
- `app/frontend/` – Flask app code and templates
- `uploads/` – directory for uploaded images
- `venv/` – optional Python virtual environment

---

## Prerequisites

- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

---

## Setup & Run

1. Clone the repository:

```bash
git clone git@github.com:Ahny678/T-SHOWCASE---DEVOPSPROJECT1.git
cd T-SHOWCASE---DEVOPSPROJECT1/
````

2. Ensure `.env` is configured with your Postgres credentials. Copy from the provided example:

```bash
cp app/frontend/.env.example .env
```

Edit `.env` and set your database credentials:

```bash
POSTGRES_DB=your_db_name
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
DATABASE_URL=postgresql://your_user:your_password@db:5432/your_db_name
```

3. Start the app with Docker Compose:

```bash
docker compose up --build
```

4. Open your browser and go to:

```
http://localhost:5000
```

5. Upload and manage images in the gallery.

---

## Notes

- Uploaded images are saved in `app/frontend/uploads` (mounted as a volume).
- Templates are in `app/frontend/templates`.
- Postgres data is stored in a Docker named volume `postgres_data`.

---

## Stop the App

```bash
docker compose down
```
