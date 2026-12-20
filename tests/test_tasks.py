
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app as fastapi_app
from app import models


@pytest.fixture
def client():
    # Create a separate in-memory test database
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    # Create tables in the test database
    Base.metadata.create_all(bind=test_engine)

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False,
    )

    # Override the normal database dependency
    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    fastapi_app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(fastapi_app) as test_client:
            yield test_client
    finally:
        fastapi_app.dependency_overrides.pop(get_db, None)
        test_engine.dispose()


def test_create_task(client):
    response = client.post(
        "/tasks/",
        json={"title": "Test task"},
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Test task"
    assert data["completed"] is False
    assert isinstance(data["id"], int)


def test_get_tasks(client):
    client.post(
        "/tasks/",
        json={"title": "Retrieve this task"},
    )

    response = client.get("/tasks/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == "Retrieve this task"


def test_update_task(client):
    created = client.post(
        "/tasks/",
        json={"title": "Original task"},
    ).json()

    response = client.put(
        f"/tasks/{created['id']}",
        json={
            "title": "Updated task",
            "completed": True,
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated task"
    assert response.json()["completed"] is True


def test_delete_task(client):
    created = client.post(
        "/tasks/",
        json={"title": "Delete this task"},
    ).json()

    task_id = created["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204

    remaining = client.get("/tasks/")

    assert remaining.status_code == 200
    assert remaining.json() == []


def test_update_missing_task(client):
    response = client.put(
        "/tasks/9999",
        json={
            "title": "Missing task",
            "completed": True,
        },
    )

    assert response.status_code == 404


def test_delete_missing_task(client):
    response = client.delete("/tasks/9999")

    assert response.status_code == 404
