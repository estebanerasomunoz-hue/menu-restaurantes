#Estudiante: Hanier Esteban Eraso Muñoz 
# Función para calcular el precio final
def calcular_precio(precio_base, categoria, categoria_objetivo, umbral):

    if categoria.lower() == categoria_objetivo.lower() and precio_base > umbral:
        precio_final = precio_base - (precio_base * 0.15)
    else:
        precio_final = precio_base

    return precio_final


# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 18000],
    ["Pizza", "Comida Rapida", 25000],
    ["Limonada", "Bebidas", 7000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Ensalada", "Saludable", 15000],
    ["Pasta", "Plato Fuerte", 28000]
]

# Validar categoría
while True:
    categoria_objetivo = input("Ingrese la categoría para la promoción: ")

    if categoria_objetivo.strip() != "":
        break
    else:
        print("La categoría no puede estar vacía.")

# Validar umbral
while True:
    try:
        umbral = float(input("Ingrese el precio mínimo para aplicar el descuento: "))

        if umbral >= 0:
            break
        else:
            print("El precio debe ser mayor o igual a 0.")

    except ValueError:
        print("Debe ingresar un número válido.")

print("\n========== MENÚ DEL RESTAURANTE ==========\n")

i = 0

while True:

    if i >= len(menu):
        break

    nombre = menu[i][0]
    categoria = menu[i][1]
    precio_base = menu[i][2]

    precio_final = calcular_precio(
        precio_base,
        categoria,
        categoria_objetivo,
        umbral
    )

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio base: $", precio_base)
    print("Precio final: $", round(precio_final, 2))
    print("------------------------------------")

    i += 1
