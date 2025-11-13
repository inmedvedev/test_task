from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.api import router
from src.db.session import Base, create_engine, create_session_factory


@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = create_engine()
    session_factory = create_session_factory(engine)
    app.state.db_engine = engine
    app.state.db_session_factory = session_factory

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    try:
        yield
    finally:
        await engine.dispose()


app = FastAPI(title="Calc Service", lifespan=lifespan)
app.include_router(router)
