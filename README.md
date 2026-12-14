# Agent Command Center

Agent Command Center is a full-stack web prototype that demonstrates communication and task coordination between three agents:

- **Controller** — receives the user's task, divides the work, and combines the final reports.
- **Agent Alpha** — acts as the analyst and identifies the goal, constraints, and success criteria.
- **Agent Beta** — acts as the executor and creates an actionable implementation plan.

The project has a React-based dashboard and a FastAPI backend. Agent behavior is simulated locally, so the application does not require an external AI API or API key.

---

## Features

- Command an agent team from a clean mission-control interface.
- Watch live communication between the Controller and both agents.
- View the current operation and task status.
- Receive a final synthesized result.
- Reset the workspace and start another task.
- Responsive layout for desktop and smaller screens.
- In-memory backend state suitable for a local demonstration.

---

## Technology Stack

### Frontend

- React 19
- Vite 8
- JavaScript
- CSS

### Backend

- Python 3
- FastAPI
- Uvicorn
- Pydantic

---

## Project Structure

```text
krr project/
|-- backend/
|   |-- main.py              # FastAPI application and simulated agent workflow
|   `-- requirements.txt     # Python dependencies
|-- public/                  # Static frontend assets
|-- src/
|   |-- App.jsx              # Main React dashboard
|   |-- App.css              # Dashboard styling
|   |-- index.css            # Global styling
|   `-- main.jsx             # React entry point
|-- index.html
|-- package.json
|-- vite.config.js
`-- README.md
```

---

## How the System Works

1. The user submits a task through the React interface.
2. The frontend sends the task to `POST /api/tasks`.
3. The Controller marks the task as running.
4. Agent Alpha analyzes the request and identifies the intended outcome.
5. Agent Beta receives the analysis and prepares an execution plan.
6. Both agents send their reports back to the Controller.
7. The Controller synthesizes the reports into a final result.
8. The frontend polls `GET /api/status` every 700 milliseconds and updates the conversation panel.

All communication is currently simulated with timed asynchronous tasks. It is ready to be replaced by real AI agent or tool integrations.

---

## Prerequisites

Install the following on Windows:

- Python 3.10 or newer
- Node.js 20 or newer
- npm

Check the installations:

```powershell
py --version
node --version
npm --version
```

---

## Installation

Open PowerShell in the project directory:

```powershell
cd "C:\Users\hp\Desktop\krr project"
```

### 1. Install Backend Dependencies

```powershell
py -m pip install -r backend/requirements.txt
```

### 2. Install Frontend Dependencies

```powershell
$env:Path = "C:\Program Files\nodejs;" + $env:Path
npm install
```

If `node` or `npm` is still not recognized after installation, close and reopen PowerShell or add `C:\Program Files\nodejs\` to the Windows `PATH`.

---

## Running the Application

Start the backend in the first terminal:

```powershell
cd "C:\Users\hp\Desktop\krr project"
py -m uvicorn backend.main:app --reload --port 56878
```

The FastAPI server will be available at:

- Application API: `http://127.0.0.1:56878`
- Swagger documentation: `http://127.0.0.1:56878/docs`
- OpenAPI specification: `http://127.0.0.1:56878/openapi.json`

Start the frontend in a second terminal:

```powershell
cd "C:\Users\hp\Desktop\krr project"
$env:Path = "C:\Program Files\nodejs;" + $env:Path
npm run dev
```

Open the dashboard at:

- `http://localhost:5173`

Keep both terminals running while using the application.

---

## Using the Dashboard

1. Enter a task in the **Task command** box.
2. Select **Send to agents**.
3. Observe the Controller assigning work.
4. Watch Agent Alpha and Agent Beta exchange findings.
5. Wait for the Controller to produce the final result.
6. Select **Reset** to clear the conversation and begin another task.

Only one task can run at a time.

---

## API Endpoints

### Get Current Task Status

```http
GET /api/status
```

Example response:

```json
{
  "status": "completed",
  "prompt": "Create a project launch checklist",
  "messages": [],
  "currentStep": "Task completed",
  "result": "Task acknowledged..."
}
```

Status values:

- `idle` — no task is running
- `running` — agents are processing a task
- `completed` — the task has finished

### Submit a Task

```http
POST /api/tasks
Content-Type: application/json
```

Request body:

```json
{
  "prompt": "Create a project launch checklist"
}
```

Response:

```json
{
  "accepted": true
}
```

### Reset the Session

```http
POST /api/reset
```

Response:

```json
{
  "accepted": true
}
```

---

## Development Commands

### Frontend

```powershell
npm run dev      # Start the Vite development server
npm run build    # Create a production build
npm run preview  # Preview the production build
npm run lint     # Run Oxlint
```

### Backend

```powershell
py -m uvicorn backend.main:app --reload --port 56878
```

---

## Building for Production

Create the frontend build:

```powershell
npm run build
```

The optimized files are written to the `dist/` directory.

---

## Configuration

The frontend API address is currently defined in `src/App.jsx`:

```javascript
const API_URL = 'http://127.0.0.1:56878'
```

The backend CORS configuration in `backend/main.py` allows:

- `http://localhost:5173`
- `http://127.0.0.1:5173`

If you change the frontend or backend port, update both locations.

---

## Current Limitations

This project is a working UI and communication-flow prototype. It does not yet include:

- Real LLM API integration
- Persistent database storage
- Authentication or authorization
- Multiple concurrent users
- Per-user task queues
- Agent memory across sessions
- File, browser, or terminal tool execution
- Streaming responses
- Production deployment configuration

Task state is held in memory and is lost when the backend process restarts.

---

## Suggested Future Enhancements

- Connect Agent Alpha and Agent Beta to an LLM provider.
- Add separate model, prompt, and role configuration.
- Add real task tools such as file operations or web search.
- Store tasks and messages in SQLite or PostgreSQL.
- Use WebSockets or Server-Sent Events for live updates.
- Add authentication and role-based access.
- Add task history and reusable agent templates.
- Support parallel tasks and agent workers.
- Add automated frontend and backend tests.
- Add Docker and CI/CD deployment support.

---

## Troubleshooting

### Frontend Cannot Connect to the Backend

Confirm that the FastAPI server is running on port `56878`, then verify:

```text
http://127.0.0.1:56878/api/status
```

Make sure `const API_URL` in `src/App.jsx` matches the backend address.

### Port is Already in Use

Find an available port and update the frontend and README consistently:

```powershell
py -m uvicorn backend.main:app --reload --port 56879
```

Then change the frontend API URL to `http://127.0.0.1:56879`.

### Node.js or npm is Not Recognized

Try:

```powershell
$env:Path = "C:\Program Files\nodejs;" + $env:Path
node --version
npm --version
```

For a permanent fix, add `C:\Program Files\nodejs\` to the Windows user or system `PATH`.

### Python is Not Recognized

Try:

```powershell
py --version
```

If `py` is unavailable, verify that Python was installed and added to `PATH`.
