from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

notes = [] 

class Note(BaseModel):
    title : str 
    content : str 


@app.get("/")
def home():
    return {"message" : "Notes API running "}



@app.post("/notes/")
def create_note(note:Note):
    notes.append(note)
    return note

@app.get("/notes/")
def get_notes():
    return notes

@app.put("/notes/{index}")
def update_note(index : int , note : Note):
    if index >= len(notes):
        raise HTTPException(status_code=404 , detail="Note not found")
    
    notes[index] = note
    return note


@app.delete("/notes/{index}")
def delete_note(index:int):
    if index >= len(notes):
        raise HTTPException(status_code=404 , detail="Note not found")
    
    return notes.pop(index)
