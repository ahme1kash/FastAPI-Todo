from fastapi import APIRouter,HTTPException,status
from app.models import Todo, TodoCreate, TodoUpdate
from app.database import todos,current_id

router = APIRouter(prefix="/todos", tags=["Todos"])
@router.post("/",status_code = status.HTTP_201_CREATED)
def create_todo(todo:TodoCreate):
    global current_id

    new_todo = Todo(
        id = current_id,
        title = todo.title,
        completed = todo.completed
    )
    todos.append(new_todo)
    current_id += 1

    return new_todo

@router.get("/")
def get_todos():

    return todos

@router.get('/{todo_id}')
def get_todo_by_id(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code = 404,detail="Todo not found")

@router.delete('/{todo_id}' , status_code=status.HTTP_204_NO_CONTENT)
def delete_todo_by_id(todo_id:int):
    for idx,todo in enumerate(todos):
        if todo.id == todo_id:
            del todos[idx]
            return
    raise HTTPException(status_code=404, detail="Todo Not Found")

@router.put('/{todo_id}')
def update_todo(todo_id:int,updated_todo:TodoCreate):
    for todo in todos:
        if todo.id == todo_id:
            for field,value in updated_todo.model_dump().items():
                setattr(todo,field,value)
            return todo
    raise HTTPException(status_code=404,detail="Todo not found")

@router.patch('/{todo_id}')
def patch_todo(todo_id:int,updated_todo:TodoUpdate):
    for todo in todos:
        if todo.id == todo_id:
            for field,value in updated_todo.model_dump(exclude_unset=True).items():
                setattr(todo,field,value)
            return todo
    raise HTTPException(status_code=404,detail="Todo not found")
