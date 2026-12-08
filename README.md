# Cabinet API demo

A small portfolio demo of the backend shape I use at work: a Python API that checks the input, a retry around a flaky partner call, and tests for both the happy path and the rejection.

This is sample data. It is not a production cabinet and it does not talk to real telephony.

## Run

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Or:

```bash
docker compose up --build
```

Open `http://127.0.0.1:8000/docs`.

## What to try

Accepted:

```bash
curl -X POST http://127.0.0.1:8000/calls \
  -H "Content-Type: application/json" \
  -d '{"subscriber_id": 1, "phone": "+12025550123", "status": "answered"}'
```

Rejected: a phone that is not in international form, an unknown subscriber, or a status outside `queued`, `answered`, `busy`, `failed`. A rejected call is not stored.

## Tests

```bash
pytest
```

The page that draws these rows lives in [status-board-demo](https://github.com/lidi-kitti/status-board-demo).
