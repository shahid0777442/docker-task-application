# Docker Task Application

A mobile-friendly task manager app built with Python (Flask) and SQLite, packaged with Docker.

## Project structure

    app.py              Flask app and REST API
    templates/          HTML page
    static/             CSS and JavaScript
    requirements.txt    Python dependencies
    Dockerfile          Image build instructions
    .dockerignore       Files kept out of the image

## Requirements

Docker Desktop (Windows/macOS) or Docker Engine (Linux).

## Build and run

    docker build -t docker-task-app .
    docker run -d --name docker-task-app -p 5000:5000 -v docker-task-data:/app/data docker-task-app

Open http://localhost:5000 in a browser. On macOS, if port 5000 is busy,
use `-p 8080:5000` and open http://localhost:8080.

## Open on a phone

Connect the phone to the same Wi-Fi and open `http://<computer-ip>:5000`.
There is no login, so use this only on a trusted network.

## Verify

    docker ps
    docker logs docker-task-app
    curl http://localhost:5000/health

## Stop and remove

    docker stop docker-task-app
    docker rm docker-task-app

Tasks stay in the `docker-task-data` volume. To delete them: `docker volume rm docker-task-data`.

## API

| Method | Path | Action |
|---|---|---|
| GET | /api/tasks | List tasks |
| POST | /api/tasks | Add task: `{"title": "..."}` |
| PATCH | /api/tasks/<id> | Toggle done |
| DELETE | /api/tasks/<id> | Delete task |
| GET | /health | Health check |

## Output

![Docker Task Application running in a browser](screenshots/output.png)
