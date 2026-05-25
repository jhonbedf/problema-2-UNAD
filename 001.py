#definimos nuestros productos
#matriz
#[Producto, categoria, precio]


productos =[
            ["Jugo de naranja", "Bebidas", 4000],
            ["Torta de banano", "Postres", 8000],
            ["Mondongo", "Sopas", 30000],
            ["Sancocho de pescado", "Sopas", 30000],
            ["Bandeja paisa", "Tipico", 36000],
            ["Parillada", "Tipico", 40000],
]


#definimos funcion

def calcular_precio_final(categoria, precio):
    categoria_objetivo= "Tipico" #definimos nuestra categoria a evaluar
    umbral = 32000 #determinamos el umbral
    descuento = 0.15

    #definimos logica de aplicacion de descuento

    if categoria == categoria_objetivo and precio > umbral:  

        precio_final= precio -(precio * descuento)
    else:
        precio_final = precio

    return precio_final

#recorremos la matriz

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]


    precio_final = calcular_precio_final(categoria, precio_base)



    print("---------------------")

    print("producto: ", nombre)
    print("categoria: ", categoria)
    print("precio base: ", precio_base)
    print("precio final: ", precio_final)
