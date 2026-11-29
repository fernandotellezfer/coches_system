import mysql.connector
from tkinter import messagebox

try:
    conexion=mysql.connector.connect(
        host="127.0.0.1",
        user='root',
        password='',
        database='bd_coches'
    )
    cursor=conexion.cursor(buffered=True)

except:
    messagebox.showerror("Error ", "Por el momento no es posible conectarse a la base de datos, intentenlo mas tarde ...")