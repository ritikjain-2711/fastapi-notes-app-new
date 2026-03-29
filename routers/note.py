from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse
from config.db import db
from fastapi.templating import Jinja2Templates
from schemas.note import noteEntity,notesEntity
from fastapi.staticfiles import StaticFiles
from modules.note import Notes
db_obj = db()
conn = db_obj.dbConnection()




note = APIRouter()
templates = Jinja2Templates(directory="templates")
note.mount("/static",StaticFiles(directory="static"),name="static")


@note.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    docs = conn.notes.notes.find({})
    
    newdocs = notesEntity(docs)
    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={"id": 1,'newDocs':newdocs},
    
)

@note.post("/add_note")
async def create_item(request:Request):
    form = await request.form()
    form_dict = dict(form)
    print(form_dict)
    form_dict['important'] = True if form_dict.get('important') == 'on' else False
    print("Hello Friends",form)
    inserted_one = conn.notes.notes.insert_one(form_dict)
    return {
        'Status':"Successfully Created"
    }