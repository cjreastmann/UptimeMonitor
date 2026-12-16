# Uptime Monitor

A Python project that checks whether websites, Minecraft servers and Steam game servers are up. The goal is a cloud-deployed status page with search.

**Status:** early development. Project structure and dependencies are set up.

## Planned features

- Website checks (status code and response time)
- Minecraft server checks (status, latency, player count)
- Steam services, game player counts and individual server checks
- Warnings for unusual drops in player counts
- Searchable status page

## Tech stack

- **Current:** Python, httpx, mcstatus, python-a2s, pytest
- **Planned:** FastAPI, PostgreSQL, React, Docker, GitHub Actions, Terraform

## Setup (Windows PowerShell)

```
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```