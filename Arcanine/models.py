from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Review(SQLModel, Table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    play_name: str = Field(index=True)
    reviewer_name: str
    rating: int = Field(ge=1, le=5)
    comment: str
    creater_at: datetime = Field(default_factory=datetime.now)

class ReviewCreate(SQLModel):
    Play_name: str
    reviewer_name: str
    rating: int
    comment: str

class ReadReview(SQLModel):
    id: int
    Play_name: str
    reviewer_name: str
    rating: int
    comment: str
    created_at: datetime

class ReviewUpdate(SQLModel):
    rating: Optional[int] = Field(default=None, ge=1, le=5)
    comment: Optional[str]= None











