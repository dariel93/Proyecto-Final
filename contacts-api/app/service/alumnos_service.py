from repository.alumnos_repository import Alumnos_Repository
from model.alumnos_model import Alumno

class AlumnosService:
    repo = Alumnos_Repository()
    
    def alta_alumno(self, alumno:Alumno):
        if self.repo.find_by_email(alumno.email):
            return None                                 
        return self.repo.save(alumno)
    
    def todos_alumnos(self):
        return self.repo.find_all()
    
    def buscar_alumnos(self, curso:str):
        return self.repo.find_by_course(curso)
    
    def eliminar_alumno(self, email:str):
        self.repo.delete_by_email(email)
        
    def eliminar_alumno(self, email:str):
        alumno=self.repo.find_by_email(email)
        if alumno!=None:
            self.repo.delete_by_email(email)
        return alumno