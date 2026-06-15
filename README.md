# Event Management System

A simple beginner-friendly **Event Management System** built with Python (Flask) and SQLite. Manage Events, Attendees, and Organizers through a clean web interface — all in just 2 files.

---

## Features

- **Events** — Add, view, edit, and delete events
- **Attendees** — Register and manage attendees for events
- **Organizers** — Add and manage event organizers
- **Search** — Live search on every table
- **Simple UI** — Tab-based interface with popup forms

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Flask |
| Database | SQLite (via Flask-SQLAlchemy) |
| Frontend | HTML, CSS, JavaScript (vanilla) |

---

## Project Structure

```
Event Management System/
├── app.py               # Flask app — all routes and database models
├── templates/
│   └── index.html       # Frontend — all HTML, CSS, and JavaScript
└── instance/
    └── events.db        # SQLite database (auto-created on first run)
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/event-management-system.git
cd event-management-system
```

### 2. Install dependencies

```bash
pip install flask flask-sqlalchemy
```

### 3. Run the app

```bash
python app.py
```

### 4. Open in browser

```
http://localhost:5000
```

The database (`events.db`) is created automatically on the first run — no setup needed.

---

## How to Use

1. **Add an Organizer first** — go to the Organizers tab and click **+ Add Organizer**
2. **Create an Event** — go to the Events tab, click **+ Add Event**, and pick an organizer
3. **Register Attendees** — go to the Attendees tab, click **+ Add Attendee**, and pick an event
4. Use the **Edit** and **Delete** buttons in each row to update or remove records

---

## API Endpoints

The app also exposes a simple REST API:

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/organizers` | List all organizers |
| POST | `/organizers` | Add a new organizer |
| PUT | `/organizers/<id>` | Update an organizer |
| DELETE | `/organizers/<id>` | Delete an organizer |
| GET | `/events` | List all events |
| POST | `/events` | Add a new event |
| PUT | `/events/<id>` | Update an event |
| DELETE | `/events/<id>` | Delete an event |
| GET | `/attendees` | List all attendees |
| POST | `/attendees` | Add a new attendee |
| PUT | `/attendees/<id>` | Update an attendee |
| DELETE | `/attendees/<id>` | Delete an attendee |

---

## Requirements

- Python 3.8+
- Flask
- Flask-SQLAlchemy

Install all at once:

```bash
pip install flask flask-sqlalchemy
```

---

## License

This project is open source and available under the [MIT License](LICENSE).
