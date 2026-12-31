# Creator deals: practice repo

A small API for creators, their brand deals and their payouts. It's practice code with made-up data, built for rehearsing a live coding round. It has five tickets to fix and three pull requests to review.

## Set up

You need Git and Python 3.12 or newer.

**1. Make a virtual environment and switch it on.**

Mac or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows, in Command Prompt:

```bat
python -m venv .venv
.venv\Scripts\activate
```

**2. Install the packages and run the tests.**

```bash
python -m pip install -r requirements.txt
python -m pytest
```

You should see `10 failed, 5 passed`. The failures are the bugs you're here to fix.

**3. Start the app, then open http://127.0.0.1:8000/docs in your browser.**

```bash
python -m uvicorn app.main:app --reload
```

Press Ctrl+C to stop it. To start again with fresh data, stop the app and delete `practice.db`.

## What's inside

| File | What it does |
| --- | --- |
| `app/main.py` | The API routes |
| `app/models.py` | The database tables |
| `app/schemas.py` | The shapes of the data going in and out |
| `app/deals.py` | Saves deals that brands send |
| `app/creators.py` | Lists creators and their brands |
| `app/reports.py` | The earnings report |
| `app/payouts.py` | Pays creators, using the pretend payment company in `app/provider.py` |
| `app/briefs.py` | Reads a brand's brief, using the pretend AI model in `app/ai.py` |
| `app/seed.py` | The sample data |
| `tests/` | One test file per ticket |

## What to do

- Fix the bugs in [TICKETS.md](TICKETS.md).
- Review the branches in [PULL_REQUESTS.md](PULL_REQUESTS.md).
