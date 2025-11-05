from fastapi import FastAPI, Depends
from typing import Annotated
from pydantic import BaseModel
from sqlalchemy import select

from base import *
from models import *


class FeedBackSchema(BaseModel):
    id: int
    text: str
    rank: int

    class Config:
        from_attributes = True


async def get_session():
    async with async_session() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_session)]


app = FastAPI()


@app.get("/feedbacks/all")
async def get_all_feedbacks(session: SessionDep):
    feedbacks = await session.execute(select(FeedBack))
    if feedbacks:
        return feedbacks.scalars().all()
    return "bad"


@app.post("/feedbacks/create")
async def write_feedback(feedback: FeedBackSchema, session: SessionDep):
    new_fb = FeedBack(id=feedback.id, rank=feedback.rank, text=feedback.text)
    session.add(new_fb)
    await session.commit()
    await session.refresh(new_fb)
    return {"Запись добавлена": FeedBackSchema.from_orm(new_fb)}
