
import mysql.connector
db_conn_obj=mysql.connector.connect(
    host="localhost",
    user="root",
    database="d11_oops",
    password="12345"
)
cur_obj=db_conn_obj.cursor()

