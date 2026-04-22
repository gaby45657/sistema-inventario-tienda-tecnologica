# importamos librerias
from flask import Flask, request, render_template, url_for, redirect
import sqlite3

app = Flask(__name__)

# CREACION DE BASE DE DATOS Y TABLAS SEGUN ESTRUCTURAS
# CREAMOS UNA FUNCION
def init_database():
    # CREAMOS LA BASE DE DATOS
    conn = sqlite3.connect("Inventario.db")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS productos(
            id INTEGER PRIMARY KEY,
            nombre TEXT NOT NULL,
            categoria TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL
        )
        """   
    )
    conn.commit()
    conn.close()
# Inicializa la creacion de la base de datos
init_database()
    
    
    

@app.route("/")
def index():
    #conexion a la BD
    conn = sqlite3.connect("Inventario.db")
    #Permite manejar registros en forma de diccionario
    conn.row_factory = sqlite3.Row
    
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    
    return render_template('index.html', productos=productos)


# ruta para create.html formulario de registro
@app.route("/create")
def create():
    return render_template("create.html")

# Ruta para guardar el nuevo registro
@app.route("/save", methods=["POST"])
def save():
    nombre = request.form["nombre"]
    categoria = request.form["categoria"]
    precio = request.form["precio"]
    stock = request.form["stock"]

    conn = sqlite3.connect("Inventario.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO productos(nombre, categoria, precio, stock)
        VALUES (?, ?, ?, ?)
        """, 
        (nombre, categoria, precio, stock))

    conn.commit()
    conn.close()

    return redirect("/")


# ruta para editar los registros
@app.route("/edit/<int:id>")
def producto_edit(id):
    conn = sqlite3.connect("Inventario.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM productos WHERE id = ?", (id,))
    producto = cursor.fetchone()

    conn.close()

    return render_template("edit.html", producto=producto)

    
# Ruta para actualizar lo editado --> form de edit
@app.route("/update", methods=["POST"])
def update():
    id = request.form["id"]
    nombre = request.form["nombre"]
    categoria = request.form["categoria"]
    precio = request.form["precio"]
    stock = request.form["stock"]

    conn = sqlite3.connect("Inventario.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE productos
        SET nombre=?, categoria=?, precio=?, stock=?
        WHERE id=?
    """, (nombre, categoria, precio, stock, id))

    conn.commit()
    conn.close()

    return redirect("/")

# Ruta para borrar un producto
@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("Inventario.db")
    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM productos WHERE id = ?
        """,
        (id,))

    conn.commit()
    conn.close()

    return redirect("/")







if __name__ == "__main__":
    app.run(debug=True)
