
from app import app
from app import mysql
from flask import render_template

@app.route('/detalles/<int:id>')
def detalles(id):
    cursor = mysql.connection.cursor()

    cursor.execute('SELECT * FROM helados WHERE id = %s', (id,))

    helado = cursor.fetchone()

    cursor.close()

    if helado is None:
        return 'Helado no encontrado', 404

    return render_template('detalles.html', helado=helado)
