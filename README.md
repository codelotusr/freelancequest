# FreelanceQuest

A freelancing platform built for my bachelor's project. A client posts a gig, selects an applicant and reviews submitted work. Freelancers can track their applications, message other users and earn badges as they complete missions.

## Explore the code

| Feature | Where to start |
| --- | --- |
| Job lifecycle | [Django REST views](backend/gigs/views.py) and [workflow tests](backend/gigs/tests/test_gigs.py) |
| Account access | [Registration and login tests](backend/users/tests/test_users.py) |
| Messaging | [Django Channels consumer](backend/chat/consumers.py) and [history tests](backend/chat/tests/test_chat.py) |
| Deployment for development | [Compose services](docker-compose.yml) and [backend image](backend/Dockerfile) |

```mermaid
flowchart TD
  A["TypeScript frontend · 5173"] -->|HTTP and WebSockets| B["Django and Daphne · 8000"]
  B -->|Application records| C["PostgreSQL 15"]
  B -->|Channel messages| D["Redis 7"]
```

## Local development

Use Docker Compose v2 and Python 3 on a fresh checkout. Run these commands from the root. The setup script generates local development credentials and refuses to overwrite an existing environment file.

```sh
python3 scripts/init_dev.py
docker compose config --quiet
docker compose up --build
```

Open [the frontend](http://localhost:5173) after the backend starts. The [development watcher](backend/devwatch.py) runs migration commands before starting Daphne. Generated migrations can appear in the working tree.

## Check the backend

In another terminal, run

```sh
docker compose ps
docker compose exec backend python manage.py check
docker compose exec backend pytest users/tests gigs/tests chat/tests gamification/tests
docker compose logs --tail=50 backend
```

Stop the services with `docker compose down`. PostgreSQL stores its data in a named volume. Keep the matching credentials when reusing an existing volume. If you already have a database, ensure the values in `backend/.env` match it.

This setup uses development servers, source mounts and automatic migrations. Keep it local.
