from sqlmodel import Session, select
from models.birdspotting import Birdspotting, BirdspottingCreate

class BirdspottingRepository:
    def __init__(self, session: Session):
        self.session = session
    
    def get_all(self):
        statement = select(Birdspotting)
        items = self.session.exec(statement).all()
        return items

    def insert(self, payload: BirdspottingCreate):
        item = Birdspotting.model_validate(payload)
        self.session.add(item)
        self.session.commit()
        self.session.refresh(item)
        return item