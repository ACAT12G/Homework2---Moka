from enum import Enum

class Persona():
    def __init__(self, idPersona, nombre, correo):
        self.idPersona = idPersona
        self.nombre = nombre
        self.correo = correo

    def login(self):
        while True:
            nuevo_nombre = input("Escriba su nombre: ")
            if nuevo_nombre.strip() == "": 
                print("El nombre no puede estar vacío.")
                self.nombre = "Anon"
                break
            else:
                self.nombre = nuevo_nombre
                print(f"Su nuevo nombre es {self.nombre}")
                break
        while True:
            try:
                self.idPersona = int(input("Escriba su nuevo ID: "))
                print(f"Su nuevo ID es {self.idPersona}")
                break
            except ValueError:
                print("El ID debe ser un numero entero.")
                self.idPersona = 1234
        while True:
            nuevo_correo = input("Escriba su nuevo correo: ")
            if nuevo_correo.strip() == "":
                print("El correo no puede estar vacío.")
                self.correo = "anon@gmail.com"
                break
            else:
                self.correo = nuevo_correo
                print(f"Su nuevo correo es {self.correo}")
                break

    def logout(self):
        print("Logout exitoso")

    def actualizarPerfil(self):
        act = int(input("1 = Nombre. 2 = Correo. 3 = ID - Vas a cambiar?: "))

        match act:
            case 1:
                while True:
                    nuevo_nombre = input("Escriba su nombre: ")
                    if nuevo_nombre.strip() == "":
                        print("El nombre no puede estar vacío.")
                    else:
                        self.nombre = nuevo_nombre
                        print(f"Su nuevo nombre es {self.nombre}")
                        break
            case 2:
                while True:
                    nuevo_correo = input("Escriba su nuevo correo: ")
                    if nuevo_correo.strip() == "":
                        print("El correo no puede estar vacío.")
                    else:
                        self.correo = nuevo_correo
                        print(f"Su nuevo correo es {self.correo}")
                        break
            case 3:
                while True:
                    try:
                        self.idPersona = int(input("Escriba su nuevo ID: "))
                        print(f"Su nuevo ID es {self.idPersona}")
                        break
                    except ValueError:
                        print("Error: El ID debe ser un numero entero. Intenta de nuevo.")
            case _: 
                print("N/A")

class Cliente(Persona):
    def __init__(self, idPersona, nombre, correo, puntosFidelidad):
        super().__init__(idPersona, nombre, correo)
        self.puntosFidelidad = puntosFidelidad
        self.historialPedidos = []

    def realizarPedido(self, Pedido):
        self.historialPedidos.append(Pedido)
        self.puntosFidelidad += 10
        print("Se ha realizado el pedido. Has obtenido 10 puntos!")

    def consultarHistorial(self):
        for pedido in self.historialPedidos:
            print(pedido)

    def canjearPuntos(self, puntos):
        prod = int(input("¿Qué producto deseas canjear? [1 = Bebida (10 puntos), 2 = Postre (15 puntos)]: "))
        while prod:
            match prod:
                case 1:
                    puntos = 10
                    if self.puntosFidelidad >= puntos:
                        self.puntosFidelidad -= puntos
                        print("Has canjeado una bebida por tus puntos.")
                        Cliente.realizarPedido(self, Pedido(0, [Bebida(0, "Bebida misteriosa", 0, "Mediano", temperatura.CALIENTE)], estado.PENDIENTE, 0)) #Realmente no me queria complicar aqui, al añadir aun mas ciclos match para diferentes opciones, perdon profe!
                    else:
                        print("No tienes suficientes puntos.")
                    break
                case 2:
                    puntos = 15
                    if self.puntosFidelidad >= puntos:
                        self.puntosFidelidad -= puntos
                        print("Has canjeado un postre por tus puntos.")
                        self.historialPedidos.append(Pedido(0, [Postre(0, "Postre misterioso", 0, "True", "True")], estado.PENDIENTE, 0))
                    else:
                        print("No tienes suficientes puntos.")
                    break
                case _:
                    print("Nada...")
                    break
        

class rol(Enum):
    BARISTA = 1
    MESERO = 2
    GERENTE = 3

class Empleado(Persona):
    def __init__(self, idPersona, nombre, correo, idEmpleado, rol):
        super().__init__(idPersona, nombre, correo)
        self.idEmpleado = idEmpleado
        self.rol = rol

    def actualizarInventario(self, inventario, ingrediente, cantidad):
        inventario.ingredientes[ingrediente] = inventario.ingredientes.get(ingrediente, 0) + cantidad
    
    def cambiarEstadoPedido(self, pedido):
        if pedido.estado == estado.PENDIENTE:
            pedido.estado = estado.PREPARANDO
        elif pedido.estado == estado.PREPARANDO:
            pedido.estado = estado.ENTREGADO

#--------------------------------------------------------------------------------

class ProductoBase():
    def __init__(self, idProducto, nombre, precioBase):
        self.idProducto = idProducto
        self.nombre = nombre
        self.precioBase = precioBase

    def __str__(self):
        return self.nombre

class temperatura(Enum):
    FRIA = 1
    CALIENTE = 2

class Bebida(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, size, temperatura):
        super().__init__(idProducto, nombre, precioBase)
        self.size = size
        self.temperatura = temperatura
        self.modificadores = []

    def agregarExtra(self, extra, precio):
        self.modificadores.append((extra, precio))

    def calcularPrecioFinal(self):
        total = self.precioBase
        for e in self.modificadores:
            total += e[1]
        return f"El total de {self.nombre} ({self.size}, {self.temperatura.name}) con extras: {[e[0] for e in self.modificadores]} es ${total}"
    
class Postre(ProductoBase):
    def __init__(self, idProducto, nombre, precioBase, esVegano, sinGluten):
        super().__init__(idProducto, nombre, precioBase)
        self.esVegano = esVegano
        self.sinGluten = sinGluten

# --------------------------------------------------------------------------------

class estado(Enum):
    PENDIENTE = 1
    PREPARANDO = 2
    ENTREGADO = 3

class Pedido():
    def __init__(self, idPedido, productos, estado, total):
        self.idPedido = idPedido
        self.productos = productos
        self.estado = estado
        self.total = total
    
    def calcularTotal(self):
        total = 0
        for p in self.productos:
            total += p.precioBase
        self.total = total
        return f"El total del pedido {self.idPedido} es ${self.total}"
    
    def validarStock(self, inventario):
        for wa in self.productos:
            if inventario.ingredientes.get(wa.nombre, 0) <= 0:
                return False
        return True

    def __str__(self):
        return f"Pedido ID: {self.idPedido} | Estado: {self.estado.name} | Total: ${self.total} | Productos: {[str(p) for p in self.productos]}" #Muchas gracias Gemini.


class Inventario():
    def __init__(self, ingredientes, producto):
        self.ingredientes = {}
        self.producto = {}

    def reducirStock(self, cantidad, ingrediente):
        if ingrediente in self.ingredientes and self.ingredientes[ingrediente] >= cantidad:
            self.ingredientes[ingrediente] -= cantidad
        else:
            self.notificarFaltante(ingrediente, cantidad)
    
    def notificarFaltante(self, producto, cantidad):
        print(f"El producto {producto} esta agotado por {cantidad} unidades.")

    def __str__(self):
        if not self.ingredientes:
            return "No hay nada..."
            
        info = "El inventario:\n"
        for ingrediente, cantidad in self.ingredientes.items():
            info += f"• {ingrediente}: {cantidad} unidades\n"
        return info