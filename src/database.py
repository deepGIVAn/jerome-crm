from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from typing import AsyncGenerator
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")

Base = declarative_base()

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args["check_same_thread"] = False

engine = create_async_engine(
	DATABASE_URL,
	echo=False,
	future=True,
	pool_pre_ping=True,  # Add this — reconnects on stale connections
	connect_args=connect_args,
)

async_session = async_sessionmaker(
	bind=engine,
	expire_on_commit=False,
)

async def init_db():
	pass
	# from src.base.models import PulseItem, ContactEnquiry, PWAInstallation
	# async with engine.begin() as conn:
	# 	await conn.run_sync(Base.metadata.create_all)

async def get_db() -> AsyncGenerator[AsyncSession, None]:
	async with async_session() as session:
		yield session