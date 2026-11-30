# Personal AI Assistant

A beginner-friendly AI assistant web app built with Flask, MySQL, and the OpenAI API. It includes account registration and login, chat history, short-term conversation memory, feedback, and an admin-managed knowledge base.

## Features

- User registration and secure password hashing
- Login, logout, and role-protected admin pages
- AI assistant for learning, coding, writing, planning, and general questions
- Recent conversation context is included in AI requests so follow-up questions make sense
- MySQL stores conversations, feedback, users, and knowledge-base entries
- Knowledge-base fallback when no API key is configured or the AI provider is unavailable
- Responsive chat interface and voice input where supported by the browser
- Health endpoint at `/health`

## Requirements

- Python 3.10+
- MySQL 8+
- Optional OpenAI API key for AI-generated answers

## Setup (Windows)

1. Install Python and MySQL.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

   ```bat
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```bat
   py -m pip install -r requirements.txt
   ```

5. Create the database and tables by running `schema.sql` in MySQL Workbench, or:

   ```bat
   mysql -u root -p < schema.sql
   ```

6. Copy `.env.example` to a new file named `.env`. Fill in your own MySQL credentials and a long random `FLASK_SECRET_KEY`. Never commit `.env` or share API keys/passwords.
7. (Optional) Add your OpenAI API key to `OPENAI_API_KEY` in `.env`. Without it, the app uses the admin knowledge base and a fallback message.
8. Create the first admin account:

   ```bat
   py create_admin.py
   ```

9. Start the app:

   ```bat
   py app.py
   ```

10. Open `http://127.0.0.1:5000` in your browser.

## Environment variables

| Variable | Purpose |
|---|---|
| `FLASK_SECRET_KEY` | Random secret used to sign sessions |
| `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME` | MySQL connection settings |
| `OPENAI_API_KEY` | Optional key for model-generated responses |
| `OPENAI_MODEL` | Model name (default: `gpt-4o-mini`) |
| `FLASK_DEBUG` | Set to `1` only for local development |
| `HOST`, `PORT` | Local server bind address and port |
| `COOKIE_SECURE` | Set to `1` when deployed behind HTTPS |

## Routes

- `/` landing page
- `/register`, `/login`, `/logout` authentication
- `/chat` assistant chat
- `POST /api/chat` authenticated JSON chat endpoint
- `/history` signed-in user's conversation history
- `/feedback` feedback form
- `/admin` admin dashboard
- `/admin/knowledge` knowledge-base management
- `/admin/feedback` feedback review
- `/health` database connectivity check

## Chat API

Send a POST request to `/api/chat` with a logged-in session and JSON body:

```json
{"message": "Can you explain Java inheritance?"}
```

The response contains `answer`, `conversation_id`, and `timestamp`.

## Security and deployment notes

This is an educational portfolio project, not a production-ready service. Use a unique secret key, keep `.env` out of Git, rotate any credentials that may have been exposed, and disable debug mode outside local development. Before public deployment, add CSRF protection, rate limiting, secure HTTPS cookies, database migrations, and a production WSGI server.
