from fastapi import FastAPI, status, HTTPException
from uuid import uuid4
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

class Task(BaseModel):
    id:str
    title:str
    completed: bool = False

class TaskCreate(BaseModel):
    title:str

class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None

class BookCreate(BaseModel):
    book : str

tasks: list[Task] = []
book: str = {}




@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return tasks    


@app.post("/tasks", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    task = Task(id=str(uuid4()), title=payload.title, completed=False)
    tasks.append(task)
    return task


@app.get("/lbook")
def lbook():
    return {f'любимая книга {book}'}


@app.post("/bookadd", status_code=status.HTTP_200_OK)
def set_favorite_book(payload: BookCreate):
    global book
    book = payload.book
    return {"message": f"Любимая книга '{book}' сохранена"}