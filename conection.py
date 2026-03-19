import mysql.connector
from mysql.connector import Error

def conectar_bd():
    try:
        conn = mysql.connector.connect(
            host='',
            database='',
            user='',
            password='' 
        )
        if conn.is_connected():
            print("[INFO] Conexión a la base de datos exitosa.")
            return conn
    except Error as e:
        print("[ERROR] No se pudo conectar a la base de datos:", e)
        return None
