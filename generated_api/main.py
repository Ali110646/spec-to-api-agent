
from fastapi import FastAPI
from routers import events

app = FastAPI(title="Generated API")

app.include_router(events.router)
