from flask import Flask
from dotenv import load_dotenv
import os
from flask_mysqldb import MySQL

app = Flask(__name__)

load_dotenv()

app.config['MYSQL_HOST'] = os.getenv('servidor')
app.config['MYSQL_USER'] = os.getenv('usuario')
app.config['MYSQL_PASSWORD'] = os.getenv('password')
app.config['MYSQL_DB'] = os.getenv('database')
app.config['MYSQL_CURSORCLASS'] = os.getenv('resultado')

mysql = MySQL(app)

from logica.index import *
from logica.crear import *
from logica.editar import *
from logica.eliminar import *
from logica.detalles import *

if __name__ == '__main__':
    app.run(port=3000, debug=True)
