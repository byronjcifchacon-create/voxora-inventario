from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter()

class Pelicula(BaseModel):
    titulo: str
    anio: int
    genero: str
    duracion_min: int
    rating: float


class PeliculaCreada(Pelicula):
    id: int

catalogo: dict[int, Pelicula] = {
    1: Pelicula(titulo="El Padrino", anio=1972, genero="Drama", duracion_min=175, rating=9.2),
    2: Pelicula(titulo="Interestelar", anio=2014, genero="Ciencia ficción", duracion_min=169, rating=8.6),
    3: Pelicula(titulo="Parásitos", anio=2019, genero="Thriller", duracion_min=132, rating=8.5),
    4: Pelicula(titulo="Relatos Salvajes", anio=2014, genero="Comedia negra", duracion_min=122, rating=8.1),
    5: Pelicula(titulo="Mad Max: Furia en la Carretera", anio=2015, genero="Acción", duracion_min=120, rating=8.1),
}

@router.get("/peliculas/{pelicula_id}", response_model=Pelicula)
def obtener_pelicula(pelicula_id: int) -> Pelicula:
    pelicula = catalogo.get(pelicula_id)
    if pelicula is None:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró ninguna película con id={pelicula_id} en el catálogo.",
        )
    return pelicula


@router.get("/peliculas", response_model=list[Pelicula])
def listar_peliculas(
    genero: str | None = Query(default=None, description="Filtrar por género (case-insensitive)"),
) -> list[Pelicula]:
    peliculas = list(catalogo.values())
    if genero is None:
        return peliculas
    genero_normalizado = genero.strip().lower()
    return [p for p in peliculas if p.genero.lower() == genero_normalizado]


@router.post("/peliculas", response_model=PeliculaCreada, status_code=201)
def crear_pelicula(pelicula: Pelicula) -> PeliculaCreada:
    titulo_normalizado = pelicula.titulo.strip().lower()
    for existente in catalogo.values():
        if existente.titulo.strip().lower() == titulo_normalizado:
            raise HTTPException(
                status_code=409,
                detail=f"Ya existe una película con el título '{pelicula.titulo}' en el catálogo.",
            )
    nuevo_id = max(catalogo.keys(), default=0) + 1
    catalogo[nuevo_id] = pelicula
    return PeliculaCreada(id=nuevo_id, **pelicula.model_dump())


@router.put("/peliculas/{pelicula_id}", response_model=PeliculaCreada)
def actualizar_pelicula(pelicula_id: int, pelicula: Pelicula) -> PeliculaCreada:
    if pelicula_id not in catalogo:
        raise HTTPException(
            status_code=404,
            detail=f"No se puede actualizar: no existe ninguna película con id={pelicula_id} en el catálogo.",
        )
    catalogo[pelicula_id] = pelicula
    return PeliculaCreada(id=pelicula_id, **pelicula.model_dump())


@router.delete("/peliculas/{pelicula_id}")
def eliminar_pelicula(pelicula_id: int) -> dict[str, str]:
    if pelicula_id not in catalogo:
        raise HTTPException(
            status_code=404,
            detail=f"No se encontró ninguna película con id={pelicula_id} en el catálogo.",
        )
    eliminada = catalogo.pop(pelicula_id)
    return {
        "mensaje": f"La película '{eliminada.titulo}' (id={pelicula_id}) fue eliminada correctamente del catálogo."
    }