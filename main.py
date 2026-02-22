from fastapi import FastAPI, HTTPException  
from pydantic import BaseModel, Field

app = FastAPI()

storage = []
next_id = 1

class NoteCreate(BaseModel):
    title: str
    content: str

class Note(BaseModel):
    id: int
    title: str
    content: str

class NoteUpgrade(BaseModel):
    title: str = Field(...)
    content: str = Field(...)

@app.post('/notes')
async def create_note(note: NoteCreate):
    global next_id

    new_note = Note(
        id=next_id,
        title = note.title,
        content = note.content
    )

    next_id += 1
    storage.append(new_note)
    return {'received': new_note}

@app.get('/notes')
async def get_notes():
    if not storage:
        return {"message": "Нет заметок", "notes": []}
    return storage

@app.get('/notes/{id}')
async def search_note(id: int):
    for note in storage:
        if note.id == id:
            return note

    raise HTTPException(status_code=404, detail='Заметка не найдена')

@app.put('/notes/{id}')
async def put_notes(id: int, note_data:NoteUpgrade):
    for note in storage:
        if note.id == id:
            note.title = note_data.title
            note.content = note_data.content
            return note

    raise HTTPException(status_code=404, detail='Заметка не найдена')

@app.delete('/notes/{id}')
async def delete_notes(id: int):
    for i, note in enumerate(storage):
        if note.id == id:
            delete_note = storage.pop(i)
            return {"message": "Заметка успешно удалена", "deleted": delete_note}

    raise HTTPException(status_code=404, detail='Заметка не найдена')