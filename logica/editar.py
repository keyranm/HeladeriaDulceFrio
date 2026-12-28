
from app import app, mysql
from flask import render_template, request, redirect
import os
from werkzeug.utils import secure_filename

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):

    cursor = mysql.connection.cursor()

    if request.method == 'POST':

        nombre = request.form['nombre']
        sabor = request.form['sabor']
        presentacion = request.form['presentacion']
        precio = request.form['precio']
        stock = request.form['stock']
        disponible = request.form['disponible']

        imagen = request.files['imagen']

        if imagen and imagen.filename:
            nombre_imagen = secure_filename(imagen.filename)

            imagen.save(os.path.join(
                app.config['UPLOAD_FOLDER'],
                nombre_imagen
            ))

            cursor.execute("""
                UPDATE helados SET
                nombre=%s, sabor=%s, presentacion=%s,
                precio=%s, stock=%s, imagen=%s, disponible=%s
                WHERE id=%s
            """, (
                nombre, sabor, presentacion,
                precio, stock, nombre_imagen,
                disponible, id
            ))

        else:
            cursor.execute("""
                UPDATE helados SET
                nombre=%s, sabor=%s, presentacion=%s,
                precio=%s, stock=%s, disponible=%s
                WHERE id=%s
            """, (
                nombre, sabor, presentacion,
                precio, stock, disponible, id
            ))

        mysql.connection.commit()
        cursor.close()

        return redirect('/')

    cursor.execute('SELECT * FROM helados WHERE id=%s', (id,))
    helado = cursor.fetchone()

    cursor.close()

    if helado is None:
        return redirect('/')

    return render_template('editar.html', helado=helado)
