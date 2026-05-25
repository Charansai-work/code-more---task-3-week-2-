# Task 3: Automating Application Deployment with Docker Compose

A multi-container application using **Flask** (web) + **Redis** (database),
orchestrated with Docker Compose.

## Architecture

```
┌─────────────────────────────────────┐
│         Docker Compose              │
│                                     │
│  ┌──────────────┐  ┌─────────────┐  │
│  │  Flask App   │  │    Redis    │  │
│  │  (port 5000) │◄─│ (port 6379) │  │
│  └──────────────┘  └─────────────┘  │
└─────────────────────────────────────┘
```

## Project Structure
```
docker-compose-app/
├── app.py              # Flask web application
├── requirements.txt    # Python dependencies
├── Dockerfile          # Flask container build instructions
├── docker-compose.yml  # Multi-container orchestration
└── README.md
```

## How to Run

### Start all containers
```bash
docker-compose up
```

### Start in background (detached)
```bash
docker-compose up -d
```

### Visit the app
Open: http://localhost:5000

### Stop all containers
```bash
docker-compose down
```

### Stop and remove volumes
```bash
docker-compose down -v
```

## Useful Commands

| Command | Description |
|---|---|
| `docker-compose ps` | List running services |
| `docker-compose logs` | View logs from all containers |
| `docker-compose logs web` | Logs from Flask only |
| `docker-compose restart web` | Restart Flask container |
| `docker-compose build` | Rebuild images |

## Key Concepts Learned
- `services` — defines each container
- `depends_on` — Flask waits for Redis to start
- `volumes` — Redis data persists across restarts
- `ports` — maps container port to host port
- Service name as hostname — Flask connects to Redis via `redis:6379`

## Common Challenges
- Port 5000 already in use → change to `"8080:5000"` in docker-compose.yml
- Redis connection refused → ensure `depends_on: redis` is set
- Changes not reflecting → run `docker-compose build` then `up`
