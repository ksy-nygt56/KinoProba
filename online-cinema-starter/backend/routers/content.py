
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import Content, Episode, Rating, Like
from deps import get_db, get_current_user, require_admin
from schemas import ContentIn, ContentOut, EpisodeIn, RatingIn
from typing import Optional, List

router = APIRouter(prefix="/content", tags=["content"])

def compute_rating(db: Session, content_id: int) -> float:
    avg = db.query(func.avg(Rating.score)).filter(Rating.content_id == content_id).scalar()
    return round(float(avg or 0.0), 2)

@router.get("/catalog", response_model=list[ContentOut])
def catalog(
    db: Session = Depends(get_db),
    type: Optional[str] = None,
    genre: Optional[str] = None,
    country: Optional[str] = None,
    year: Optional[int] = None,
    min_rating: Optional[float] = None,
    q: Optional[str] = None,
    skip: int = 0, limit: int = 50,
):
    query = db.query(Content)
    if type: query = query.filter(Content.type == type)
    if genre: query = query.filter(Content.genres.ilike(f"%{genre}%"))
    if country: query = query.filter(Content.country.ilike(f"%{country}%"))
    if year: query = query.filter(Content.year == year)
    if q: query = query.filter(Content.title.ilike(f"%{q}%"))
    items = query.offset(skip).limit(limit).all()
    out = []
    for c in items:
        rating = compute_rating(db, c.id)
        out.append(ContentOut(
            id=c.id, type=c.type, title=c.title, description=c.description,
            year=c.year, country=c.country, genres=c.genres, poster_url=c.poster_url,
            backdrop_url=c.backdrop_url, trailer_url=c.trailer_url, sources=c.sources or [],
            subtitle_tracks=c.subtitle_tracks or [], rating=rating
        ))
    if min_rating is not None:
        out = [x for x in out if x.rating >= min_rating]
    return out

@router.get("/{content_id}", response_model=ContentOut)
def get_content(content_id: int, db: Session = Depends(get_db)):
    c = db.get(Content, content_id)
    if not c: raise HTTPException(404, "Not found")
    rating = compute_rating(db, c.id)
    return ContentOut(
        id=c.id, type=c.type, title=c.title, description=c.description,
        year=c.year, country=c.country, genres=c.genres, poster_url=c.poster_url,
        backdrop_url=c.backdrop_url, trailer_url=c.trailer_url, sources=c.sources or [],
        subtitle_tracks=c.subtitle_tracks or [], rating=rating
    )

@router.post("/{content_id}/rate")
def rate(content_id: int, payload: RatingIn, user=Depends(get_current_user), db: Session = Depends(get_db)):
    if not db.get(Content, content_id): raise HTTPException(404, "Not found")
    existing = db.query(Rating).filter(Rating.user_id==user.id, Rating.content_id==content_id).first()
    if existing:
        existing.score = payload.score
    else:
        db.add(Rating(user_id=user.id, content_id=content_id, score=payload.score))
    db.commit()
    return {"ok": True, "rating": compute_rating(db, content_id)}

@router.post("/{content_id}/like")
def like(content_id: int, user=Depends(get_current_user), db: Session = Depends(get_db)):
    if not db.get(Content, content_id): raise HTTPException(404, "Not found")
    exists = db.query(Like).filter(Like.user_id==user.id, Like.content_id==content_id).first()
    if exists:
        db.delete(exists); db.commit()
        return {"liked": False}
    else:
        db.add(Like(user_id=user.id, content_id=content_id)); db.commit()
        return {"liked": True}

@router.get("/likes/my")
def my_likes(user=Depends(get_current_user), db: Session = Depends(get_db)):
    likes = db.query(Like).filter(Like.user_id==user.id).all()
    ids = [l.content_id for l in likes]
    items = db.query(Content).filter(Content.id.in_(ids)).all()
    return [{"id": c.id, "title": c.title, "poster_url": c.poster_url} for c in items]

# Admin endpoints
@router.post("", dependencies=[Depends(require_admin)])
def create_content(item: ContentIn, db: Session = Depends(get_db)):
    c = Content(
        type=item.type, title=item.title, description=item.description, year=item.year,
        country=item.country, genres=",".join(item.genres), poster_url=item.poster_url,
        backdrop_url=item.backdrop_url, trailer_url=item.trailer_url,
        sources=item.sources, subtitle_tracks=item.subtitle_tracks
    )
    db.add(c); db.commit(); db.refresh(c)
    return {"id": c.id}

@router.patch("/{content_id}", dependencies=[Depends(require_admin)])
def update_content(content_id: int, item: dict, db: Session = Depends(get_db)):
    c = db.get(Content, content_id)
    if not c: raise HTTPException(404, "Not found")
    for k,v in item.items():
        if hasattr(c, k):
            if k == "genres" and isinstance(v, list):
                setattr(c, k, ",".join(v))
            else:
                setattr(c, k, v)
    db.commit()
    return {"ok": True}

@router.delete("/{content_id}", dependencies=[Depends(require_admin)])
def delete_content(content_id: int, db: Session = Depends(get_db)):
    c = db.get(Content, content_id); 
    if not c: raise HTTPException(404,"Not found")
    db.delete(c); db.commit()
    return {"ok": True}
