from typing import Annotated

from fastapi import Depends
from sqlalchemy.orm import Session

from app.api.task_handler import TaskHandler
from app.core.exceptions import APIException
from app.data.pydantic_objects import PLTask
from app.routes.router_handler import Router
from app.services.database import get_session_api

task_router = Router.task_router


@task_router.get("/get-name", response_model=PLTask)
def get_task_by_name(
    session: Annotated[Session, Depends(get_session_api)], name: str | None = None
) -> PLTask:
    if name is None:
        raise APIException(400, "name is required")
    task = TaskHandler.get_task(session, name)

    if task is None:
        raise APIException(
            404, f"Task with name '{name}' could not be found."
        )

    return task


@task_router.get("/get-id", response_model=PLTask)
def get_task_by_id(
    session: Annotated[Session, Depends(get_session_api)], task_id: int | None = None
) -> PLTask:
    if task_id is None:
        raise APIException(400, "task_id is required")

    task = TaskHandler.get_task(session, task_id)

    if task is None:
        raise APIException(
            404, f"Task with id '{task_id}' could not be found."
        )

    return task


@task_router.post("/delete")
def delete_task_by_name(
    session: Annotated[Session, Depends(get_session_api)], name: str | None = None
):
    if name is None:
        raise APIException(400, "name is required")
    TaskHandler.delete_task(session, name)


@task_router.post("/add")
def create_task(
    session: Annotated[Session, Depends(get_session_api)], task: PLTask | None = None
) -> PLTask:
    if task is None:
        raise APIException(400, "task is required")

    return TaskHandler.add_task_to_db(session, task)


@task_router.get("/task-list")
def filter_task_by_type(
    session: Annotated[Session, Depends(get_session_api)], task_type: str | None = None
) -> list[PLTask]:
    return TaskHandler.list_tasks(session, task_type)


@task_router.post("/complete")
def complete_task(
    session: Annotated[Session, Depends(get_session_api)], name: str | None = None
) -> PLTask:
    if name is None:
        raise APIException(400, "name is required")
    task = TaskHandler.get_task(session, name)
    if task is None:
        raise APIException(404, f"Task with name '{name}' could not be found.")
    return TaskHandler.complete_task(session, task)
