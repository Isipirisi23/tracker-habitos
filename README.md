# tracker-habitos

A mobile habit & to-do app that automatically schedules recurring tasks (every N days) into your daily list, with an automatic end-of-day rollover.

> **Status:** in development — Sprint 1 (Dec 15–27, 2026): project setup and the recurrence logic.

## What it does

- **Recurring habits:** create a habit like "change the sheets every 14 days" and it shows up in your daily list by itself when it's due.
- **Daily list:** automatic and manual tasks together, visually told apart. Manual tasks can also be scheduled for future dates.
- **End of day:** close your day with a button after midnight, or it closes automatically at 6:00 AM in your time zone.
  - Unfinished manual tasks are recorded as not done.
  - Unfinished recurring tasks carry over to the next day, marked as overdue.

## Tech stack

| Layer | Technology |
| --- | --- |
| Mobile app | React Native (Expo) + TypeScript |
| API | FastAPI (Python) |
| Database | PostgreSQL |
| Tests | pytest |

### Why this stack

- **React Native (Expo) + TypeScript:** the app is meant to be used daily on a phone, so it had to be mobile. React is one of the most in-demand skills in the job market, and what I learn here also applies to web development. TypeScript adds static typing, which catches errors before running the code. I chose it over Flutter because Dart is far less used in the industry.
- **FastAPI (Python):** Python is my strongest language, which lets me focus on the hardest part of the project, the date and recurrence logic, instead of fighting the language. FastAPI is modern, validates incoming data and generates API documentation automatically. I chose it over Ruby on Rails and PHP, which I've used before but are less in demand today.
- **PostgreSQL:** the data is relational (users have habits, habits generate tasks, tasks generate history), and I already know SQL. PostgreSQL is an industry standard and fits this kind of connected data better than a NoSQL database like MongoDB.

## Project structure

```
tracker-habitos/
├── api/    # Backend: FastAPI + business logic
├── app/    # Mobile app: Expo (coming in a later sprint)
└── docs/   # Design notes and diagrams
```

## Getting started

### Requirements

- Python 3.12+

### Run the tests

```bash
cd api
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Workflow

- **Branches:** `feature/<ID>-<short-name>` → `develop` → `main`. Every change goes through a pull request; `main` and `develop` are protected.
- **Commits:** [Conventional Commits](https://www.conventionalcommits.org/) (`feat:`, `fix:`, `test:`, `docs:`, `refactor:`, `chore:`).
- **Backlog:** user stories (`US-xx`) and technical stories (`TS-xx`) are tracked as GitHub Issues in the project board.

## License

[MIT](LICENSE)