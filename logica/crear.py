
from app import app, mysql
from flask import render_template, request, redirect
import os
from werkzeug.utils import secure_filename

app.config["UPLOAD_FOLDER"] = os.path.join("static", "upload")

@app.route("/crear", methods=["GET", "POST"])
def crear():

    if request.method == "POST":

        nombre = request.form["nombre"]
        sabor = request.form["sabor"]
        presentacion = request.form["presentacion"]
        precio = request.form["precio"]
        stock = request.form["stock"]
        imagen = request.files["imagen"]
        disponible = request.form["disponible"]

        nombre_imagen = secure_filename(imagen.filename)

        os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

        imagen.save(os.path.join(app.config["UPLOAD_FOLDER"], nombre_imagen))

        cursor = mysql.connection.cursor()

        sql = """
        INSERT INTO helados
        (nombre, sabor, presentacion, precio, stock, imagen, disponible)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.execute(sql, (
            nombre,
            sabor,
            presentacion,
            precio,
            stock,
            nombre_imagen,
            disponible
        ))

        mysql.connection.commit()
        cursor.close()

        return redirect("/")

    return render_template("crear.html")
