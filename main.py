from fastapi import FastAPI,Request
from routers.note import note
app = FastAPI()

app.include_router(note)
 