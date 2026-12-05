import uuid
import pytest
from config import BASE_URL, API_TOKEN
from projects_api import ProjectsApi


@pytest.fixture(scope="session")
def api():
    assert API_TOKEN, "Укажите API_TOKEN в файле lesson_08/config.py перед запуском!"
    return ProjectsApi(BASE_URL, API_TOKEN)


@pytest.fixture
def created_project_id(api):
    """Создает временный проект перед тестом и удаляет (архивирует) его после."""
    title = f"Autotest Project {uuid.uuid4()}"
    response = api.create_project({"title": title})
    assert response.status_code == 201
    project_id = response.json()["id"]

    yield project_id

    # Очистка тестовых данных после выполнения теста
    api.update_project(project_id, {"deleted": True})


# --- 1. ТЕСТЫ ДЛЯ [POST] /api-v2/projects ---

def test_create_project_positive(api):
    title = f"New Project {uuid.uuid4()}"
    response = api.create_project({"title": title})

    assert response.status_code == 201
    body = response.json()
    assert "id" in body
    assert isinstance(body["id"], str)

    # Удаляем созданный проект за собой
    api.update_project(body["id"], {"deleted": True})


def test_create_project_negative_missing_required_title(api):
    # Обязательное поле 'title' отсутствует
    response = api.create_project({})

    assert response.status_code == 400


# --- 2. ТЕСТЫ ДЛЯ [GET] /api-v2/projects/{id} ---

def test_get_project_positive(api, created_project_id):
    response = api.get_project(created_project_id)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created_project_id
    assert "title" in body


def test_get_project_negative_not_found(api):
    non_existent_id = str(uuid.uuid4())
    response = api.get_project(non_existent_id)

    assert response.status_code == 404


# --- 3. ТЕСТЫ ДЛЯ [PUT] /api-v2/projects/{id} ---

def test_update_project_positive(api, created_project_id):
    new_title = f"Updated Title {uuid.uuid4()}"
    response = api.update_project(created_project_id, {"title": new_title})

    assert response.status_code == 200
    assert response.json()["id"] == created_project_id

    # Проверяем через GET, что название действительно обновилось
    get_response = api.get_project(created_project_id)
    assert get_response.json()["title"] == new_title


def test_update_project_negative_not_found(api):
    non_existent_id = str(uuid.uuid4())
    response = api.update_project(non_existent_id, {"title": "New Name"})

    assert response.status_code == 404
