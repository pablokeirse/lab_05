from fastapi import FastAPI
from models.species import SpeciesBase
from models.birds import BirdsBase
from models.birdspotting import BirdspottingBase
from routers import species, birds, birdspotting



app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World"}

app.include_router(species.router)
app.include_router(birds.router)
app.include_router(birdspotting.router)