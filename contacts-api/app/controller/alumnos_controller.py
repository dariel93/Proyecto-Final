from typing import List

from fastapi import APIRouter, HTTPException
from model.alumnos_model import Alumno
from service.alumnos_service import AlumnosService

router = APIRouter()
service = AlumnosService()

@router.post("/alumno", response_model=Alumno)
def guardar_alumno(alumno:Alumno):
    if service.alta_alumno(alumno)==None:
        raise HTTPException(status_code=409, detail="No admite email repetido!")
    return alumno

@router.get(path="/alumnos",response_model=List[Alumno])
def todos_alumnos():
    return service.todos_alumnos()

@router.get(path="/alumnos/porcurso", response_model=List[Alumno])
def buscar_alumnos(curso:str):
    return service.buscar_alumnos(curso)

@router.delete("/alumnos",response_model=Alumno|None)
def eliminar_alumno(email:str):
    service.eliminar_alumno(email)
    
