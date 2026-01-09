from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
app = FastAPI()

# --------------------
# Models
# --------------------

class TodoCreate(BaseModel):
    title: str
    completed: bool = False


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    completed: Optional[bool] = None


class Todo(TodoCreate):
    id: int


# --------------------
# In-memory storage
# --------------------

todos: List[Todo] = []
current_id = 1


# --------------------
# Routes
# --------------------

@app.post("/todos", status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate):
    global current_id

    new_todo = Todo(
        id=current_id,
        title=todo.title,
        completed=todo.completed
    )
    todos.append(new_todo)
    current_id += 1

    return new_todo


@app.get("/todos")
def get_todos():
    return todos


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: TodoCreate):
    for todo in todos:
        if todo.id == todo_id:
            for field, value in updated_todo.model_dump().items():
                setattr(todo, field, value)
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.patch("/todos/{todo_id}")
def patch_todo(todo_id: int, updated_todo: TodoUpdate):
    for todo in todos:
        if todo.id == todo_id:
            for field, value in updated_todo.model_dump(exclude_unset=True).items():
                setattr(todo, field, value)
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    for i, todo in enumerate(todos):
        if todo.id == todo_id:
            del todos[i]
            return
    raise HTTPException(status_code=404, detail="Todo not found")
