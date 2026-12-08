from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.retry import call_with_retry

app = FastAPI(title="Cabinet API demo", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

SUBSCRIBERS = (
    {"id": 1, "name": "Ada"},
    {"id": 2, "name": "Grace"},
)


class Store:
    def __init__(self):
        self.calls = []
        self.next_id = 1

    def reset(self):
        self.calls = []
        self.next_id = 1


store = Store()


class CallIn(BaseModel):
    subscriber_id: int = Field(gt=0)
    phone: str = Field(pattern=r"^\+[1-9]\d{9,14}$")
    status: str = Field(pattern=r"^(queued|answered|busy|failed)$")


def notify_downstream():
    """Stand-in for a partner call. The demo treats it as reliable."""
    return "ok"


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/subscribers")
def list_subscribers():
    return list(SUBSCRIBERS)


@app.get("/calls")
def list_calls():
    return list(store.calls)


@app.post("/calls", status_code=201)
def create_call(body: CallIn):
    if not any(row["id"] == body.subscriber_id for row in SUBSCRIBERS):
        raise HTTPException(status_code=404, detail="subscriber not found")
    call_with_retry(notify_downstream, attempts=3, base_delay=0.0)
    saved = {"id": store.next_id, **body.model_dump()}
    store.next_id += 1
    store.calls.append(saved)
    return saved
