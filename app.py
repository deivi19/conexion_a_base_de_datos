import pymysql as mysqul
import os
from dotenv import load_dotevn

load_dotevn
# Crear variables para la conexion
user =os.getenv('user')
password = os.getenv('password')
baseDatos = os.getenv('dataDatos')
host = os.getenv('host')

miConexion = mysqul.connect(
    host=host, user=user, database=baseDatos, password=password
)

# Crear objeto de tipo cursor necesario para hacer las operaciones
cursor = miConexion.cursor()


def agregar():
    try:
        # Producto(codigo,nombre,precio,categoria)
        producto = ("15", "TV", 2500, "Electrodomestico")
        consulta = "insert into productos values(null, %s, %s, %s, %s)"
        cursor.execute(consulta, producto)
        miConexion.commit()
        if cursor.rowcount == 1:
            print("Producto agregado correctamente")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))

# agregar()


def listar():
    try:
        consulta = "select * from productos"
        cursor.execute(consulta)
        productos = cursor.fetchall()
        for p in productos:
            print(p)
            print(p[0], p[1], p[2], p[3], p[4])
    except mysqul.Error as e:
        print(str(e))


def consultarPorCodigo(codigo):
    """Función que permite consultar un producto por su código"""
    try:
        # Usamos el parámetro recibido en lugar de hardcodearlo
        dato_codigo = (codigo,)
        consulta = "select * from productos where proCodigo=%s"
        cursor.execute(consulta, dato_codigo)
        producto = cursor.fetchone()
        if producto:
            print("Producto encontrado: ", producto)
            print(
                "Detalle:",
                producto[0],
                producto[1],
                producto[2],
                producto[3],
                producto[4],
            )
        else:
            print("No existe producto con ese código")
    except mysqul.Error as e:
        print(str(e))


def actualizar():
    try:
        # producto a actualizar identificado con código 16
        datoActualizar = ("Nevekon", 4500000, 16)
        consulta = (
            "update productos set proNombre=%s, proPrecio=%s where proCodigo=%s"
        )
        cursor.execute(consulta, datoActualizar)
        miConexion.commit()
        if cursor.rowcount == 1:
            print("Producto actualizado correctamente")
        else:
            print("No existe producto con ese código")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))


def eliminar():
    try:
        # producto a eliminar identificado con código 15
        p = (15,)
        consulta = "delete from productos where proCodigo=%s"
        cursor.execute(consulta, p)
        miConexion.commit()
        if cursor.rowcount == 1:
            print("Producto eliminado correctamente")
        else:
            print("No existe producto con ese código")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))

# eliminar()


def agregarVarios():
    try:
        # se agregan varios productos de una lista en una sola operación
        productos = [
            (16, "Zapatillas", 2500, "Calzado"),
            (17, "Pantalones", 3000, "Ropa"),
            (18, "Pantalón de cuero", 45000, "Ropa"),
        ]
        consulta = "insert into productos values(null,%s,%s,%s,%s)"
        cursor.executemany(consulta, productos)
        miConexion.commit()
        if cursor.rowcount == len(productos):
            print("Productos agregados correctamente")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))

# agregarVarios()


def consultarProductosPorCategoria():
    try:
        cat = input("Ingrese la categoria a encontrar: ")
        categoria=(cat,)
        consulta = "select * from productos where proCategoria = %s"
        cursor.execute(consulta, cat)
        productos = cursor.fetchall()

        if productos:
            print(f"Productos de la categoría '{categoria}'")
            for p in productos:
                print(p)
        else:
            print(f"No se encontraron productos en la categoría: {categoria}")
    except mysqul.Error as e:
        print(str(e))

consultarProductosPorCategoria()
