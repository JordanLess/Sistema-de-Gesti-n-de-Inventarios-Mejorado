import os
from modelos.producto import Producto


class Inventario:
    
    #Clase que gestiona la colección de productos.
    #Ahora incluye persistencia en archivo y manejo de excepciones.
    

    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        self.cargar_desde_archivo()

    
    #Carga de datos desde archivo
    
    def cargar_desde_archivo(self):
        
        #Carga los productos desde el archivo de texto.
        #Si el archivo no existe, lo crea automáticamente.
        

        try:
            if not os.path.exists(self.archivo):
                # Crear archivo vacío si no existe
                with open(self.archivo, "w") as f:
                    pass
                print("Archivo de inventario creado automáticamente.")
                return

            with open(self.archivo, "r") as f:
                for linea in f:
                    try:
                        id_producto, nombre, cantidad, precio = linea.strip().split(",")
                        producto = Producto(
                            id_producto,
                            nombre,
                            int(cantidad),
                            float(precio)
                        )
                        self.productos.append(producto)
                    except ValueError:
                        print(f"Línea corrupta ignorada: {linea.strip()}")

            print("Inventario cargado correctamente desde archivo.")

        except PermissionError:
            print("Error: No se tienen permisos para leer el archivo.")
        except Exception as e:
            print(f"Error inesperado al cargar archivo: {e}")

    #guardar datos en archivo
    def guardar_en_archivo(self):
        
        #Guarda todos los productos actuales en el archivo.
        #Sobrescribe el contenido anterior.
       

        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    linea = f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                    f.write(linea)

            print("Inventario guardado correctamente en archivo.")

        except PermissionError:
            print("Error: No se tienen permisos para escribir en el archivo.")
        except Exception as e:
            print(f"Error inesperado al guardar archivo: {e}")

    
    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("Error: Ya existe un producto con ese ID.")
                return

        self.productos.append(producto)
        self.guardar_en_archivo()
        print("Producto añadido correctamente.")

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                self.guardar_en_archivo()
                print("Producto eliminado correctamente.")
                return

        print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, nueva_cantidad=None, nuevo_precio=None):
        for p in self.productos:
            if p.get_id() == id_producto:

                if nueva_cantidad is not None:
                    p.set_cantidad(nueva_cantidad)

                if nuevo_precio is not None:
                    p.set_precio(nuevo_precio)

                self.guardar_en_archivo()
                print("Producto actualizado correctamente.")
                return

        print("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        encontrados = []
        for p in self.productos:
            if nombre.lower() in p.get_nombre().lower():
                encontrados.append(p)
        return encontrados

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for p in self.productos:
                print(p)