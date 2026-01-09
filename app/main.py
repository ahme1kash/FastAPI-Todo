from fastapi import FastAPI
from app.routes.todos import router as todo_router
app = FastAPI()

@app.get("/")
def root():
    return {"message":"FastAPI crud app started"}

app.include_router(todo_router)
