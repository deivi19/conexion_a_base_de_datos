import pymysql as mysqul

# Crear variables para la conexion
user = "root"
password = "root"
baseDatos = "tienda_adso"
host = "localhost"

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
#agregar()
def listar():
    try:
        # Corregido: 'selec' por 'select'
        consulta = "select * from productos"
        cursor.execute(consulta)
        productos = cursor.fetchall()
        for p in productos:
            print(p)
            print(p[0], p[1], p[2], p[3])
    except mysqul.Error as e:
        print(str(e))


def consultarPorCodigo(codigo):
    """_summary_
    Función que permite consultar un producto
    por su código
    Args:
        codigo (_type_): codigo del producto, de tipo entero
    """
    try:
        # En el ejemplo vamos a consultar el producto con código 15
        codigo = (15,)
        consulta = "select * from productos where proCodigo=%s"
        cursor.execute(consulta, codigo)
        producto = cursor.fetchone()
        if producto:
            print("Producto encontrado: ", producto)
            print(
                "Producto encontrado:",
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
        resultado = cursor.execute(consulta, datoActualizar)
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
        resultado = cursor.execute(consulta, p)
        miConexion.commit()
        if cursor.rowcount == 1:
            print("Producto eliminado correctamente")
        else:
            print("No existe producto con ese código")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))

eliminar()

def agregarVarios():
    try:
        # se agregan varios productos de una lista en una sola operación
        productos = [
            (18, "Zapatillas", 250000, "Calzado"),
            (19, "Pantalones", 300000, "Ropa"),
            (20, "Pantalón de cuero", 4500000, "Ropa"),
        ]
        consulta = "insert into productos values(null,%s,%s,%s,%s)"
        cursor.executemany(consulta, productos)
        miConexion.commit()
        if cursor.rowcount == len(productos):
            print("Productos agregados correctamente")
    except mysqul.Error as e:
        miConexion.rollback()
        print(str(e))


# Llamado a las funciones para probar cada funcionalidad en la BD
agregar()
# listar()
# consultarPorCodigo()
# actualizar()
# eliminar()
agregarVarios()