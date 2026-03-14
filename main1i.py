from models1i import *

user1 = Persona(1, "Jose", "jose@wuwa.com")
user2 = Persona(2, "Maria", "maria@wuwa.com")
user3 = Cliente(3, "Carlos", "carlos@wuwa.com", 100)
user4 = Cliente(4, "Ana", "ana@wuwa.com", 150)
user5 = Empleado(5, "Luis", "luis@wuwa.com", 1001, rol.GERENTE)
user6 = Empleado(6, "Laura", "laura@wuwa.com", 1002, rol.MESERO)
user7 = Empleado(7, "Pedro", "pedro@wuwa.com", 1003, rol.BARISTA)
user8 = Persona(8, "Sofia", "sofia@wuwa.com")
user9 = Persona(9, "Miguel", "miguel@wuwa.com")
user10 = Persona(10, "Elena", "elena@wuwa.com")

# Este es el test de todos los codigos por separado por si quieres ver como funcionan todos.

'''
pedido1= Pedido(1, [Bebida(1, "Latte", 100, "Mediano", temperatura.CALIENTE)], estado.PENDIENTE, 100)
pedido2= Pedido(2, [Postre(1, "Red Velvet", 200, "False", "False")], estado.ENTREGADO, 200)

Inventario1 = Inventario({"Cafe": 100, "Leche": 50}, {"Latte": 10, "Red Velvet": 5})

bebida1 = Bebida(3, "Cappuccino", 120, "Grande", temperatura.FRIA)
bebida2 = Bebida(4, "Mocha", 150, "Pequeño", temperatura.CALIENTE)

postre1 = Postre(2, "Flan", 40, "True", "True")
pedido3= Pedido(3, [postre1, bebida1], estado.PENDIENTE, 40)

user11 = Cliente(11, "Diego", "diego@wuwa.com", 0)
'''

'''
user1.login()
user1.logout()
print("="*80)
user3.realizarPedido(pedido1)
user4.realizarPedido(pedido2)
print("="*80)
user3.consultarHistorial()
user4.consultarHistorial()
print("="*80)
user5.actualizarInventario(Inventario1, "Cafe", 50)
print(Inventario1)
Inventario1.reducirStock(30, "Cafe")
print(Inventario1)
Inventario1.reducirStock(150, "Leche")
print(Inventario1)
Inventario1.reducirStock(20, "Cafe")
print(Inventario1)
print("="*80)
user6.cambiarEstadoPedido(pedido1)
print(pedido1)
print("="*80)
print("Bebidas:")
print(bebida1.calcularPrecioFinal())
bebida2.agregarExtra("Chocolate", 20)
print(bebida2.calcularPrecioFinal())
print("="*80)
print("Pedidos:")
print(pedido3.calcularTotal())
print("="*80)
print("Stock:")
user5.actualizarInventario(Inventario1, "Cafe", 100)
bebida3 = Bebida(5, "Cafe", 140, "Pequeño", temperatura.CALIENTE)
pedido4 = Pedido(4, [bebida3], estado.PENDIENTE, 120)
print(pedido4.validarStock(Inventario1))
print(pedido2.validarStock(Inventario1))
print("="*80)
user5.actualizarInventario(Inventario1, "Cafe", 200)
Inventario1.reducirStock(150, "Cafe")
Inventario1.notificarFaltante("Cafe", 150)
print("="*80)
user11.realizarPedido(pedido3)
user11.canjearPuntos(1)
'''

inventariowuwastico = Inventario({}, {})
pedidowawe = Pedido(123, [], estado.PENDIENTE, 10)
cliente_actual = Cliente(0, "", "", 0)

while True:
    print("1 = Soy empleado.")
    print("2 = Soy cliente.")
    print("3 = Salir del sistema.")
    
    try:
        iden = int(input("Quien eres? "))
    except ValueError:
        print("Opcion invalida.")
        continue

    match iden:
        case 1:
            nuevo_empleado = Empleado(0, "", "", 0, rol.BARISTA)
            nuevo_empleado.login()
            nuevo_empleado.idEmpleado = nuevo_empleado.idPersona
            
            try:
                role = int(input("Qué rol eres? 1 = Barista, 2 = Mesero, 3 = gerente: "))
                if role == 1:
                    nuevo_empleado.rol = rol.BARISTA
                elif role == 2:
                    nuevo_empleado.rol = rol.MESERO
                elif role == 3:
                    nuevo_empleado.rol = rol.GERENTE
            except ValueError:
                print("Rol invalido.")

            print("1.- Actualizar el inventario.")
            print("2.- Cambiar estado del pedido.")
            
            try:
                jempleado = int(input("Qué quieres hacer hoy? "))
            except ValueError:
                jempleado = 0

            match jempleado:
                case 1:
                    ingre = input("Qué ingrediente quieres añadir? ")
                    try:
                        cant = int(input("Y cuanto de eso? "))
                        nuevo_empleado.actualizarInventario(inventariowuwastico, ingre, cant)
                        print(inventariowuwastico)
                    except ValueError:
                        print("Numero invalido.")
                case 2:
                    nuevo_empleado.cambiarEstadoPedido(pedidowawe)
                    print(pedidowawe.estado.name)
                case _:
                    print("Nada...")
            
        case 2:
            cliente_actual.login()
            while True:
                print("1.- Realizar pedido.")
                print("2.- Consultar historial de pedidos.")
                print("3.- Revisar tus puntos de fidelidad.")
                print("4.- Canjear puntos.")
                print("5.- Regresar al inicio.")
                
                try:
                    jcliente = int(input("Este es el cafe wawa, donde wuwa sirve cafe. Qué deseas? "))
                except ValueError:
                    print("Opcion invalida.")
                    continue

                match jcliente:
                    case 1:
                        cliente_actual.realizarPedido(pedidowawe)
                    case 2:
                        cliente_actual.consultarHistorial()
                    case 3:
                        print(f"Tus puntos: {cliente_actual.puntosFidelidad}")
                    case 4:
                        cliente_actual.canjearPuntos(0)
                    case 5:
                        break
                    case _:
                        print("No hagas esperar a wuwa.")

        case 3:
            print("Adios!")
            #Se que deberia haber usado logout, pero me confundi en el orden de las cosas...
            break

        case _:
            print("Pues nada entonces.")


# Los 10 objetos:
producto1 = Bebida(1, "Espresso", 40, "Chico", temperatura.CALIENTE)
producto2 = Bebida(2, "Latte", 55, "Mediano", temperatura.CALIENTE)
producto3 = Bebida(3, "Frappe de Oreo", 85, "Grande", temperatura.FRIA)
producto4 = Bebida(4, "Te Verde", 45, "Chico", temperatura.CALIENTE)
producto5 = Bebida(5, "Limonada Mineral", 50, "Grande", temperatura.FRIA)
producto6 = Postre(6, "Brownie de Chocolate", 60, "False", "False")
producto7 = Postre(7, "Galleta de Avena", 25, "True", "False")
producto8 = Postre(8, "Cheesecake", 75, "False", "True")
producto9 = Postre(9, "Panque de Elote", 40, "False", "False")
producto10 = Postre(10, "Tartaleta de Frutas", 55, "True", "False")
    
'''
print(producto1)
print(producto2)
print(producto3)
print(producto4)
print(producto5)
print(producto6)
print(producto7)
print(producto8)
print(producto9)
print(producto10)
'''