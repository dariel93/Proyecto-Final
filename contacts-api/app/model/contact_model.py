from pydantic import BaseModel

class Contact(BaseModel):
    idContacto:int 
    nombre:str
    apellidos:str
    email:str  
    medio:str
    categoria:str
    pais:str