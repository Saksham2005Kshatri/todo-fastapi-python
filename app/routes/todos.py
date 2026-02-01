from fastapi import APIRouter, HTTPException, status
import uuid
from app.schemas import TodoStatus, TodoCreate, TodoOut, TodoUpdate
from app.storage import save_data, load_data

router = APIRouter(prefix='/api/v1/todos', tags=['todos'])

@router.get("/", response_model=list[TodoOut]) # list because returning multple todos
async def get_todos():
    data = load_data()
    return data

@router.get('/{todo_id}', response_model=TodoOut)
async def get_single_todo(id: str):
    all_todos = load_data()
    for todo in all_todos:
        if todo["id"] == id:
            return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Todo not found")




@router.post("/", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
async def create_todo(payload: TodoCreate): 
    todos = load_data()
    todo_id = str(uuid.uuid4())
    new_todo = {
        "id": todo_id,
        "title": payload.title,
        "status": TodoStatus.started
    }
    todos.append(new_todo)
    save_data(todos)
    return new_todo

@router.put("/{todo_id}", response_model=TodoOut)
async def update_todo(todo_id: str, payload: TodoUpdate):
    todos = load_data()
    for todo in todos:
        if todo['id'] == todo_id:
            if payload.title is not None:
                todo['title'] = payload.title
            if payload.status is not None:
                todo['status'] = payload.status.value
                if todo['status'] == TodoStatus.completed:
                    todos.remove(todo)
        
            save_data(todos)
            return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                        detail="Todo not found")

@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: str):
    todos = load_data()
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            save_data(todos)
            return 
    raise HTTPException(status_code=404, detail="Todo not found")
        