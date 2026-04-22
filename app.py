# importamos librerias
from flask import Flask, request, render_template, url_for, redirect
import sqlite3

app = Flask(__name__)

# CREACION DE BASE DE DATOS Y TABLAS SEGUN ESTRUCTURAS
# CREAMOS UNA FUNCION
def init_database():
    # CREAMOS LA BASE DE DATOS
    conn = sqlite3.connect("InventarioT.db")
    
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS productos(
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            marca TEXT NOT NULL,
            categoria TEXT NOT NULL,
            stock INTEGER NOT NULL,
            precio INTEGER NOT NULL,
            fecha_ingreso DATE NOT NULL
        )
        """   
    )
    conn.commit()
    conn.close()
# Inicializa la creacion de la base de 

init_database()
    
    
    

@app.route("/")
def index():
    #conexion a la BD
    conn = sqlite3.connect("InventarioT.db")
    #Permite manejar registros en forma de diccionario
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM InventarioT")
    personas = cursor.fetchall()
    
    return render_template('index.html', productos=productos)



if __name__ == "__main__":
    app.run(debug=True)