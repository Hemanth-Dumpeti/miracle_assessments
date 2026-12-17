# IT Helpdesk Assistant: React Frontend

React (Vite) frontend for the FastAPI helpdesk backend.

## Where it goes

Place this `frontend/` folder inside `IT_Helpdesk_Assistant/`, next to your backend files.

## Run

1. Start the backend (from your backend folder):
   ```bash
   uvicorn api:app --reload
   ```
   (Adjust `api:app` to your module and app name.)
2. Start the frontend:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
3. Open http://localhost:5173

The API base URL defaults to `http://127.0.0.1:8000`. To change it, copy `.env.example` to `.env`.

## CORS (required)

The browser blocks requests from port 5173 to port 8000 unless FastAPI allows it. Add this to `api.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

Without it you will see "Unable to connect to server." even when the backend is running.

## Field names

The frontend expects tickets shaped like
`{ "ticket_id": "HD-001", "requester": "...", "issue": "...", "category": "...", "status": "..." }`.
If your backend differs, edit only `fromApi` and `toApi` in `src/services/ticketApi.js`.

## Messages

| Situation | Message |
|---|---|
| Fetching tickets | Loading tickets... |
| Created | Ticket created successfully! |
| Updated | Ticket updated successfully! |
| Server unreachable | Unable to connect to server. |
| 404 from API | Ticket not found. |

## Structure

- `src/services/ticketApi.js`: all fetch calls, error translation
- `src/App.jsx`: state (tickets, loading, message, editing) and handlers
- `src/components/TicketForm.jsx`: create/edit form with validation
- `src/components/TicketList.jsx` and `TicketItem.jsx`: table and rows
