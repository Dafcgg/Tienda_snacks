#productos ={
#    "Papas": "$2500",
#    "Gaseosa": "$3000",
#    "Galletas": "$1800",
#    "Chocolate": "$2200",
#    "Jugo": "$2800",
#}
productos=["Papas","Gaseosa","Galletas","chocolate","Jugo"]
precios= [2500,3000,1800,2200,2800]

nueva_lista =[]


def ver_productos():
    print("=== Lista de productos ===")
    for i in range (len(productos)):
        print(f"{productos[i]}: ${precios[i]}")




def agregar_al_carrito ():
    nuevo =input("- Escribe un producto: ").capitalize()
    if nuevo in productos :
        nueva_lista.append(nuevo)
        print("-Se agrego correctamente.\n")
    else:
        print("-No hay en la lista.\n")

def ver_carrito():
    if len(nueva_lista) == 0:
        print("-Carrito vacio.\n")
    else:
        print("\nLista de productos:")
    for i, nuevo in enumerate(nueva_lista, 1):
        print(f"[{i}] {nuevo.strip()}")
        print()

def pagar():
    if nueva_lista:
        total_pagar=0
        for item in nueva_lista:
            total_pagar += precios [productos.index(item)]
            confirmar =input(f"¿Pagar $ {total_pagar}? (si/no):")
        if confirmar =="si":
            print("¡Gracias por su compra")
        else:
            print("No hay productos por pagar.")
    

while True:
    print("=== MENÚ ===")
    print("1. Ver productos disponibles")
    print("2. Agregar producto al carrito")
    print("3. Ver carrito de compras")
    print("4. Pagar y salir")
    print("5. Salir sin compras")

    opcion = input("Elige una opción: ")

    if opcion == "1":
      ver_productos()

    elif opcion == "2":
        agregar_al_carrito()

    elif opcion == "3":
        ver_carrito()

    elif opcion == "4":
        pagar()
        break
    elif opcion == "5":
        print("Saliste del programa.")
        break
    else:
        print("Opción no existe.\n")

