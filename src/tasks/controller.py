from src.tasks.dtos import TaskSchema
from sqlalchemy.orm import Session
from src.tasks.models import TaskModel
from fastapi import HTTPException


def create_task(body: TaskSchema, db: Session):
    data = body.model_dump()
    new_task = TaskModel(title=data["title"],
                         description=data["description"],
                         is_completed=data["is_completed"]
                         )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
   
    return {"status": "Task created Successfully", "data": new_task}


def get_task(db:Session):
    tasks = db.query(TaskModel).all()
    return {"status": "All task","data": tasks}


def get_task_by_Id(task_id:int, db:Session):
    tasks = db.query(TaskModel).get(task_id)
    if not tasks:
        raise HTTPException(status_code= 404, detail= "TAsk id does not exists")
    return {"status":"TAsk fetched Successfully", "data":tasks}


def update_task(body:TaskSchema, task_id:int, db:Session):
    tasks = db.query(TaskModel).get(task_id)
    if not tasks:
        raise HTTPException(status_code= 404, detail= "TAsk id does not exists")

    body = body.model_dump()
    for field, value in body.items():
        setattr(tasks, field, value)

    # tasks.title = body.title
    # tasks.description = body.description
    # tasks.is_completed = body.is_completed  this type is not be used in production beacuse there may be multiple fields

    db.add(tasks)
    db.commit()
    db.refresh(tasks)

    return {"status":"TAsk Updated Successfully", "data":tasks}


def delete_task(task_id:int, db:Session):
    tasks = db.query(TaskModel).get(task_id)
    if not tasks:
        raise HTTPException(status_code= 404, detail= "TAsk id does not exists")
    
    db.delete(tasks)
    db.commit()
    
    return None

    

