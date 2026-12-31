"""Shared test setup. Every test gets its own database with the sample data in it."""

import asyncio

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool

from app.db import Base, get_session
from app.main import app
from app.seed import add_sample_data


@pytest.fixture
def engine(tmp_path):
    database = (tmp_path / "test.db").as_posix()
    engine = create_async_engine(f"sqlite+aiosqlite:///{database}", poolclass=NullPool)

    async def prepare():
        async with engine.begin() as connection:
            await connection.run_sync(Base.metadata.create_all)
        async with AsyncSession(engine) as session:
            await add_sample_data(session)

    asyncio.run(prepare())
    return engine


@pytest.fixture
def client(engine):
    """Sends requests to the app, using the test database."""
    make_session = async_sessionmaker(engine, expire_on_commit=False)

    async def get_test_session():
        async with make_session() as session:
            yield session

    app.dependency_overrides[get_session] = get_test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def queries(engine):
    """A list that fills up with every SQL query the app runs."""
    seen = []

    @event.listens_for(engine.sync_engine, "before_cursor_execute")
    def record(connection, cursor, statement, parameters, context, executemany):
        seen.append(statement)

    return seen
