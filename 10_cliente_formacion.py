import httpx as http
import streamlit as st
import matplotlib.pyplot as plt

tab1,tab2,tab3=st.tabs(["Nuevo estudiante","Buscar por rango","Información cursos"])
url="Http://localhost:9000/"
with tab1:
    
    nombre=st.text_input("Nombre del estudiante:")
    curso=st.text_input("Curso:")
    email=st.text_input("Email del estudiante:")
    calificacion=st.number_input("Calificación:")
    if st.button("Guardar estudiante"):
        try:
            json={"nombre":nombre,"curso":curso,"email":email,"calificacion":calificacion}
            print(json)
            resp=http.post(url+"estudiantes",json=json)
            resp.raise_for_status()
            
            st.toast(f"Estudiante {nombre} añadido")
        except http.HTTPStatusError as e:
            print(e)
            st.toast(f"Error no se pudo añadir a {nombre}")
with tab2:
    
    nota_minima=st.number_input("Nota mínima: ")
    nota_maxima=st.number_input("Nota máxima: ")
    if st.button("Ver estudiantes"):
        resp=http.get(url+f"+"estudiantes/{nota_minima}/{nota_maxima}")
        st.table(resp.json())
with tab3:
    
    resp=http.get(url+"info")
    plt.bar([a["curso"] for a in resp.json()], [a["media"] for a in resp.json()]) 
    plt.title("Nota media por curso") 
    plt.xlabel("Curso") 
    plt.ylabel("Nota media") 
    plt.ylim(0,10)
    plt.legend()
    plt.grid(True)
    st.pyplot(plt)