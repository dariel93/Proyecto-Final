from model.alumnos_model import Alumno
from config.app_config import connection_pool

class Alumnos_Repository:
    
    def save(self, alumno:Alumno):
        sql = "INSERT INTO alumnos VALUES (%s,%s,%s,%s,%s)"
        con = connection_pool.get_connection()
        cursor = con.cursor()
        cursor.execute(sql, (alumno.idAlumno, alumno.nombre, alumno.curso, alumno.email, alumno.nota))
        con.commit()
        con.close()
        return alumno
    
    def find_all(self):
        sql="SELECT * FROM alumnos"
        con=connection_pool.get_connection()
        cursor=con.cursor(dictionary=True)
        cursor.execute(sql)
        alumnos=cursor.fetchall()
        con.close()
        return alumnos
    
    def find_by_course(self, curso:str):
        sql = "SELECT * FROM alumnos WHERE curso=%s"
        con = connection_pool.get_connection()
        cursor = con.cursor(dictionary=True)
        cursor.execute(sql, (curso,))
        alumnos=cursor.fetchall()
        con.close()
        return alumnos
    
    def find_by_email(self, email:str):
        sql = "SELECT * FROM alumnos WHERE email=%s"
        con = connection_pool.get_connection()
        cursor = con.cursor(dictionary=True)
        cursor.execute(sql, (email,))
        alumno=cursor.fetchone()
        con.close()
        return alumno
    
    def delete_by_email(self, email:str):
        sql = "DELETE FROM alumnos WHERE email=%s"
        con = connection_pool.get_connection()
        cursor = con.cursor()
        cursor.execute(sql, (email,))
        con.commit()
        con.close()