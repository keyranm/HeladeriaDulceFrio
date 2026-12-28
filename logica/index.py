
from app import app
from app import mysql
from flask import render_template

@app.route('/')
def index():
    cursor = mysql.connection.cursor()

    cursor.execute('SELECT * FROM helados')

    helados = cursor.fetchall()

    cursor.close()

    return render_template('index.html', heladitos=helados)
