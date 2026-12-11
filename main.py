
ventas = []


def mostrar_menu():
    print("\n===== TIENDA DON JUAN =====")
    print("1. Registrar venta")
    print("2. Ver ventas")
    print("3. Ver total vendido")
    print("4. Producto más vendido")
    print("5. Salir")


def registrar_venta():

    producto = input("Ingrese el nombre del producto: ")

    cantidad = int(input("Ingrese la cantidad: "))

    precio = float(input("Ingrese el precio unitario: "))

    total = cantidad * precio

    venta = {
        "producto": producto,
        "cantidad": cantidad,
        "precio": precio,
        "total": total
    }

    ventas.append(venta)

    print("Venta registrada correctamente")


def ver_ventas():

    if len(ventas) == 0:
        print("No hay ventas registradas")
        return

    print("\nVENTAS REGISTRADAS")

    for venta in ventas:

        print(
            f"Producto: {venta['producto']} | "
            f"Cantidad: {venta['cantidad']} | "
            f"Total: ${venta['total']}"
        )


def total_vendido():

    suma = 0

    for venta in ventas:
        suma += venta["total"]

    print(f"Total vendido: ${suma}")


def producto_mas_vendido():

    if len(ventas) == 0:
        print("No hay ventas registradas")
        return

    mayor = ventas[0]

    for venta in ventas:

        if venta["cantidad"] > mayor["cantidad"]:
            mayor = venta

    print(
        f"El producto más vendido es "
        f"{mayor['producto']} con "
        f"{mayor['cantidad']} unidades"
    )


def cantidad_productos_vendidos():

    total_cantidad = 0

    for venta in ventas:

        total_cantidad += venta["cantidad"]

    print(f"Cantidad total de productos vendidos: {total_cantidad}")

while True:

    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        registrar_venta()

    elif opcion == "2":

        ver_ventas()

    elif opcion == "3":

        total_vendido()

    elif opcion == "4":

        producto_mas_vendido()

    elif opcion == "5":

        print("Gracias por usar el sistema")
        break

    else:

        print("Opción no válida")