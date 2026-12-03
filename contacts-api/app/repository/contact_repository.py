from model.contact_model import Contact
from config.app_config import connection_pool

class Contact_Repository:
    
    def save(self, contact:Contact):
        sql = "INSERT INTO contactos VALUES (%s,%s,%s,%s,%s,%s,%s)"
        con = connection_pool.get_connection()
        cursor = con.cursor()
        cursor.execute(sql, (contact.idContacto, contact.nombre, contact.apellidos, contact.email, contact.medio, contact.categoria, contact.pais))
        con.commit()
        con.close()
        return contact
    
    def find_all(self):
        sql="SELECT * FROM contactos"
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