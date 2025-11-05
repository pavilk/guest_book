from sqlalchemy import Integer, CheckConstraint, String
from sqlalchemy.orm import Mapped, mapped_column
from base import Base


class FeedBack(Base):
    __tablename__ = "feedbacks"

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True, index=True)
    rank: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(String)

    __table_args__ = (
        CheckConstraint('rank BETWEEN 1 AND 10', name='check_valid_rank'),
    )
