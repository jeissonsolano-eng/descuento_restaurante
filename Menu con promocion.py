# Programa: Aplicación de promoción en el menú de un restaurante 
# Estudiante: Jeisson Solano
# Grupo:213022_529
# Programa: Ing en Electronica
# Código Fuente: autoría propia
# DIC 2026

# Matriz del menu: [Nombre del producto, Categoria, Precio base]
menu = [
    ["Bandeja paisa", "Platos especiales", 58000],
    ["Filete de pescado", "Platos especiales", 65000],
    ["Lomo en salsa", "Platos especiales", 72000],
    ["Hamburguesa", "Comidas rapidas", 32000],
    ["Pizza personal", "Comidas rapidas", 28000],
    ["Ensalada cesar", "Ensaladas", 26000],
    ["Jugo natural", "Bebidas", 9000],
    ["Postre de la casa", "Postres", 18000]
]

CATEGORIA_OBJETIVO = "Platos especiales"
UMBRAL = 50000
DESCUENTO = 0.15


# Funcion que revisa si el producto tiene promocion y calcula su precio final
def calcular_precio_final(producto):
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base

    return precio_final


# Muestra el menu disponible
def mostrar_menu():
    print("\n========== MENU DEL RESTAURANTE ==========")
    for i, producto in enumerate(menu, start=1):
        print(f"{i}. {producto[0]} - {producto[1]} - ${producto[2]:,.0f}")
    print("0. Finalizar pedido y pagar")


# Ciclo principal: permite atender varios clientes
print("BIENVENIDO AL RESTAURANTE")

continuar = "s"

while continuar == "s":
    pedido = []
    total_cliente = 0

    print("\n========== NUEVO CLIENTE ==========")

    # El cliente puede agregar varios productos a su pedido
    while True:
        mostrar_menu()

        try:
            opcion = int(input("\nSeleccione el numero del producto (0 para pagar): "))
        except ValueError:
            print("Por favor, escriba un numero valido.")
            continue

        if opcion == 0:
            break

        if opcion < 1 or opcion > len(menu):
            print("Opcion no valida. Intente nuevamente.")
            continue

        producto = menu[opcion - 1]

        try:
            cantidad = int(input("Ingrese la cantidad que desea: "))
        except ValueError:
            print("La cantidad debe ser un numero entero.")
            continue

        if cantidad <= 0:
            print("La cantidad debe ser mayor que cero.")
            continue

        precio_base = producto[2]
        precio_final = calcular_precio_final(producto)
        subtotal = precio_final * cantidad

        pedido.append([producto[0], cantidad, precio_base, precio_final, subtotal])
        total_cliente += subtotal

        print(f"Producto agregado: {producto[0]}")
        print(f"Precio base: ${precio_base:,.0f}")
        print(f"Precio final por unidad: ${precio_final:,.0f}")
        print(f"Subtotal: ${subtotal:,.0f}")

    # Presenta el resumen de la compra
    print("\n============== RESUMEN DE COMPRA ==============")

    if len(pedido) == 0:
        print("El cliente no agrego productos.")
    else:
        print(f"{'Producto':25} {'Cant.':>6} {'Precio base':>15} {'Precio final':>15} {'Subtotal':>15}")
        print("-" * 82)

        for item in pedido:
            nombre, cantidad, base, final, subtotal = item
            print(f"{nombre:25} {cantidad:>6} ${base:>14,.0f} ${final:>14,.0f} ${subtotal:>14,.0f}")

        print("-" * 82)
        print(f"TOTAL A PAGAR: ${total_cliente:,.0f}")

    # Pregunta si se desea atender a otro cliente
    while True:
        continuar = input("\n¿Desea registrar el pago de otro cliente? (s/n): ").lower().strip()
        if continuar == "s" or continuar == "n":
            break
        print("Respuesta no valida. Escriba 's' para continuar o 'n' para terminar.")

print("\nPrograma finalizado. Gracias por utilizar el sistema del restaurante.")
