# chatbot-practice

Small fullstack chat bot challenge app with minimal code: FastAPI + WebSocket + SQLAlchemy + SQLite + static HTML/JS.

## Requirements Covered
- User sends a text message in a web browser.
- Server receives the message and responds with `Acknolwedged`.
- Closing and reopening the browser shows messages in sent/received order.
- Keeps implementation small and fast to build.

## Tech Choice
- Backend: FastAPI + SQLAlchemy ORM
- Transport: WebSocket (`/ws`)
- Persistence: SQLite (`data/chat.db`)
- Frontend: static HTML + vanilla JS served by FastAPI
- Runtime: Docker Compose (single service)

## WebSocket Contract
- Client -> Server:
  - `{ "text": "hello" }`
- Server -> Client:
  - `{ "type": "history", "messages": Message[] }`
  - `{ "type": "message", "user": Message, "server": Message }`

`Message` shape:
- `{ "id": number, "role": "user" | "server", "text": string, "created_at": string }`

## Run with Docker
```bash
docker compose up --build
```

Open [http://localhost:8080](http://localhost:8080)

Stop:
```bash
docker compose down
```

## Run Locally (No Docker)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
DATA_DIR=./data uvicorn src.main:app --reload --port 8080
```

Then open [http://localhost:8080](http://localhost:8080).

## Manual Validation
1. Send a message and confirm `Server: Acknolwedged` appears.
2. Send multiple messages and verify ordering stays user/server, user/server.
3. Close browser completely and reopen; confirm full history loads in order.
4. Restart containers and confirm prior history is still present.
