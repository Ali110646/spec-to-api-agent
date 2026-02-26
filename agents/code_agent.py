import os
from utils.logger import log_think


class CodeAgent:
    def generate(self, api_contract: dict, db_schema: dict):
        log_think("Generating FastAPI backend code files...")

        os.makedirs("generated_api", exist_ok=True)

        main_code = """
from fastapi import FastAPI
from routers import events

app = FastAPI(title="Generated API")

app.include_router(events.router)
"""

        router_code = """
from fastapi import APIRouter

router = APIRouter(prefix="/events", tags=["Events"])

@router.post("/")
def create_event():
    return {"message": "Event created successfully"}

@router.get("/")
def get_events():
    return {"events": []}

@router.post("/{event_id}/rsvp")
def rsvp_event(event_id: int):
    return {"message": "RSVP successful"}
"""

        os.makedirs("generated_api/routers", exist_ok=True)

        with open("generated_api/main.py", "w") as f:
            f.write(main_code)

        with open("generated_api/routers/events.py", "w") as f:
            f.write(router_code)

        return "FastAPI code generated successfully"
