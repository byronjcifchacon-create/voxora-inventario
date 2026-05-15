from fastapi import FastAPI
from pelicula import router as peliculas_router

app = FastAPI()

app.include_router(peliculas_router)