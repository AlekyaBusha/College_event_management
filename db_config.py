from flask import Flask
from flask_mysqldb import MySQL

app = Flask(__name__)

app.secret_key = 'your_secret_key'

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''   # put your MySQL password if any
app.config['MYSQL_DB'] = 'college_event_db'

mysql = MySQL(app)