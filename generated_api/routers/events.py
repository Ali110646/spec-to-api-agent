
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
