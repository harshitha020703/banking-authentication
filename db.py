import mysql.connector

def connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345678",
        database="authen"
    )


