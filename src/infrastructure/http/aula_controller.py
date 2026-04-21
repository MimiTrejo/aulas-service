from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.application.service.aula_service import AulaService
from src.infrastructure.db.aula_repository_impl import AulaRepositoryImpl

app = FastAPI(title='Aulas Service', description='Microservicio para gestionar aulas')

# Assuming MySQL connection
database_url = 'mysql+pymysql://user:password@localhost/aulas_db'
aula_repo = AulaRepositoryImpl(database_url)
aula_service = AulaService(aula_repo)

class AulaCreate(BaseModel):
    nombre: str
    capacidad: int

class AulaUpdate(BaseModel):
    nombre: str
    capacidad: int

class AulaResponse(BaseModel):
    id: int
    nombre: str
    capacidad: int

@app.get('/aulas', response_model=list[AulaResponse])
def get_aulas():
    aulas = aula_service.get_all_aulas()
    return [AulaResponse(id=a.id, nombre=a.nombre, capacidad=a.capacidad) for a in aulas]

@app.get('/aulas/{aula_id}', response_model=AulaResponse)
def get_aula(aula_id: int):
    aula = aula_service.get_aula_by_id(aula_id)
    if not aula:
        raise HTTPException(status_code=404, detail='Aula not found')
    return AulaResponse(id=aula.id, nombre=aula.nombre, capacidad=aula.capacidad)

@app.post('/aulas', response_model=AulaResponse, status_code=201)
def create_aula(aula: AulaCreate):
    new_aula = aula_service.create_aula(aula.nombre, aula.capacidad)
    return AulaResponse(id=new_aula.id, nombre=new_aula.nombre, capacidad=new_aula.capacidad)

@app.put('/aulas/{aula_id}')
def update_aula(aula_id: int, aula: AulaUpdate):
    aula_service.update_aula(aula_id, aula.nombre, aula.capacidad)
    return {'message': 'Aula updated'}

@app.delete('/aulas/{aula_id}')
def delete_aula(aula_id: int):
    aula_service.delete_aula(aula_id)
    return {'message': 'Aula deleted'}
