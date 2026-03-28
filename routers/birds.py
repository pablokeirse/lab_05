from typing import List, Annotated
from fastapi import APIRouter, Depends
from sqlmodel import Session
from database import get_session
from models.birds import Birds, BirdsCreate
from repositories.birds import BirdsRepository

router = APIRouter(prefix="/birds", tags=["Birds"])

def get_birds_repository(
    session: Annotated[Session, Depends(get_session)],
) -> BirdsRepository:
    return BirdsRepository(session)

@router.get("/", response_model=List[Birds])
async def get_birds(repo: Annotated[BirdsRepository, Depends(get_birds_repository)]):
    return repo.get_all()

@router.post("/", response_model=Birds)
async def add_birds(birds: BirdsCreate, repo: Annotated[BirdsRepository, Depends(get_birds_repository)]):
    return repo.insert(birds)