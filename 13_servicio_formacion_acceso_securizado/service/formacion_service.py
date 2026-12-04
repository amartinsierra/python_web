import httpx as http
import polars as pl
from model.estudiantes_model import Estudiante,Alumno,Info_Curso
class Formacion_Service:
    url="http://localhost:8000/alumnos"
    url_login="http://localhost:8000/login"
    token:str
    USERNAME="user1"
    PASSWORD="user1"
    def __init__(self):
        self.token=self.obtener_token()
        #Obtiene el token al principio llamando a la dirección del controlador
        #de login
    def obtener_token(self):
        try:
            response = http.post(self.url_login, json={"username": self.USERNAME, "password": self.PASSWORD})
            response.raise_for_status()
            return response.json().get("access_token")
        except http.HTTPStatusError:
            raise Exception("Error al obtener el token de acceso")

    def alta_estudiante(self,estudiante:Estudiante):
        try:
            #le ponemos un 0 porque nos obliga a indicar el idAlumno, que no se usa
            #para la inserción
            alumno:Alumno=Alumno(0,estudiante.nombre,estudiante.curso,estudiante.email,estudiante.calificacion)
            headers={"Authorization":f"Bearer {self.token}"}
            respuesta = http.post(self.url,json=vars(alumno),headers=headers)
            respuesta.raise_for_status()
            return True
        except http.HTTPStatusError as e:
            print(e)
            return False

         
    def buscar_por_rango(self,min:float,max:float):
        headers={"Authorization":f"Bearer {self.token}"}
        resp=http.get(self.url,headers=headers)
        alumnos=resp.json()
        alumnos=list(filter(lambda a:a["nota"]>=min and a["nota"]<=max,alumnos)) #lista de alumnos filtrados
        return list(map(lambda a:Estudiante(nombre=a["nombre"],curso=a["curso"],email=a["email"],calificacion=a["nota"]),alumnos))
        
    def obtener_datos(self):
        headers={"Authorization":f"Bearer {self.token}"}
        resp=http.get(self.url,headers=headers)
        alumnos=resp.json()
        dt=pl.DataFrame(alumnos)
        #agrupa por curso y para cada grupo añade una columna
        #con la nota media de cada curso
        df_group=dt.group_by("curso").agg(pl.col("nota").mean().alias("media"))
        df_group=df_group.to_dicts()
        #transforma en una lista de objetos Info_Curso
        return list(map(lambda a:Info_Curso(**a),df_group))
        
        