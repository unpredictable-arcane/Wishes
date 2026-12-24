from fastapi import APIRouter, Depends, Query, HTTPException
from sqlmodel import Session, select, func
from models import Review, ReviewCreate, ReadReview,  ReviewUpdate
from database import get_session

router = APIRouter(prefix="/review", tags=["reviews"])

@router.post("/", response_model=ReadReview)
def create_review(review: ReviewCreate, session: Session = Depends(get_session)):
    db_review = Review(**review.model_dump())
    session.add(db_review)
    session.commit()
    session.refresh(db_review)
    return db_review

@router.get("/", response_model=list[ReadReview])
def list_reviews(
    play_name:str | None = Query(None, description="Filter by theplay name"),
    skip: int = Query(0, ge=0, description="Number of reviews to skip"),
    limit: int = Query(10, ge=1, le=50, description="Maximum reviews to return"),
    session: Session = Depends(get_session)
):
    query = select(Review)
    if play_name:
        query = query.where(Review.play_name == play_name)

    query = query.offset(skip).limit(limit)

    reviews = session.exec(query).all()
    return reviews

@router.get("/average/{play_name}")
def get_average_rating(play_name: str, session: Session = Depends(get_session)):
    result = session.exec(
        select(func.avg(Review.rating), func.count(Review.id)), where(
            Review.play_name == play_name
        )
    ).first()

    avg_rating, total_reviews = result
    if total_reviews == 0:
        raise HTTPException(status_code=404, detail=f"No review found for ths {play_name}")

    return{
        "play_name": play_name, 
        "average_rating": round(avg_rating, 2),
        "total_reviews": total_reviews
    }

@router.get("/{review_id}", )

