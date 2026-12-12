import random
import pytest
from sqlalchemy import create_engine, text
from lesson_09.config import DB_CONNECTION_STRING


@pytest.fixture
def db_connection():
    engine = create_engine(DB_CONNECTION_STRING)
    connection = engine.connect()
    yield connection
    connection.close()
    engine.dispose()


def generate_subject_id(connection):
    while True:
        random_id = random.randint(10000, 999999)
        query = text("SELECT 1 FROM subject WHERE subject_id = :id")
        exists = connection.execute(query, {"id": random_id}).fetchone()
        if not exists:
            return random_id


def test_add_subject(db_connection):
    subject_id = generate_subject_id(db_connection)
    title = "Geography"

    try:
        insert_sql = text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:id, :title)"
        )
        db_connection.execute(
            insert_sql, {"id": subject_id, "title": title}
        )
        db_connection.commit()

        select_sql = text(
            "SELECT subject_title FROM subject WHERE subject_id = :id"
        )
        result = db_connection.execute(
            select_sql, {"id": subject_id}
        ).fetchone()

        assert result is not None
        assert result[0] == title
    finally:
        delete_sql = text("DELETE FROM subject WHERE subject_id = :id")
        db_connection.execute(delete_sql, {"id": subject_id})
        db_connection.commit()


def test_update_subject(db_connection):
    subject_id = generate_subject_id(db_connection)
    initial_title = "History"
    updated_title = "World History"

    try:
        insert_sql = text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:id, :title)"
        )
        db_connection.execute(
            insert_sql, {"id": subject_id, "title": initial_title}
        )
        db_connection.commit()

        update_sql = text(
            "UPDATE subject SET subject_title = :title "
            "WHERE subject_id = :id"
        )
        db_connection.execute(
            update_sql, {"id": subject_id, "title": updated_title}
        )
        db_connection.commit()

        select_sql = text(
            "SELECT subject_title FROM subject WHERE subject_id = :id"
        )
        result = db_connection.execute(
            select_sql, {"id": subject_id}
        ).fetchone()

        assert result is not None
        assert result[0] == updated_title
    finally:
        delete_sql = text("DELETE FROM subject WHERE subject_id = :id")
        db_connection.execute(delete_sql, {"id": subject_id})
        db_connection.commit()


def test_delete_subject(db_connection):
    subject_id = generate_subject_id(db_connection)
    title = "Biology"

    try:
        insert_sql = text(
            "INSERT INTO subject (subject_id, subject_title) "
            "VALUES (:id, :title)"
        )
        db_connection.execute(
            insert_sql, {"id": subject_id, "title": title}
        )
        db_connection.commit()

        delete_sql = text("DELETE FROM subject WHERE subject_id = :id")
        db_connection.execute(delete_sql, {"id": subject_id})
        db_connection.commit()

        select_sql = text(
            "SELECT subject_title FROM subject WHERE subject_id = :id"
        )
        result = db_connection.execute(
            select_sql, {"id": subject_id}
        ).fetchone()

        assert result is None
    finally:
        cleanup_sql = text("DELETE FROM subject WHERE subject_id = :id")
        db_connection.execute(cleanup_sql, {"id": subject_id})
        db_connection.commit()
