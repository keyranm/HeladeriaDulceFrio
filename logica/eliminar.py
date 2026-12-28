
from app import app, mysql
from flask import redirect

@app.route('/eliminar/<int:id>')
def eliminar(id):

    cursor = mysql.connection.cursor()

    cursor.execute('DELETE FROM helados WHERE id=%s', (id,))

    mysql.connection.commit()

    cursor.close()

    return redirect('/')
