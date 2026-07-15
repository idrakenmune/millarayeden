
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opción: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def cupos_genero(genero):
    total = 0
    for codigo, datos in peliculas.items():
        if datos[1].lower() == genero.lower():
            total += cartelera[codigo][1]
    print(f"El total de cupos disponibles es: {total}")

def busqueda_precio(p_min, p_max):
    resultados = []
    for codigo, datos in cartelera.items():
        precio, cupos = datos
        if p_min <= precio <= p_max and cupos > 0:
            titulo = peliculas[codigo][0]
            resultados.append(f"{titulo}--{codigo}")
    if resultados:
        resultados.sort()
        print("Las películas encontradas son:", resultados)
    else:
        print("No hay películas en ese rango de precios.")

def buscar_codigo(codigo):
    return codigo.upper() in cartelera

def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        cartelera[codigo][0] = nuevo_precio
        return True
    return False

def validar_codigo(codigo):
    return codigo.strip() != "" and codigo.upper() not in peliculas

def validar_texto(texto):
    return texto.strip() != ""

def validar_duracion(duracion):
    return duracion.isdigit() and int(duracion) > 0

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ['A', 'B', 'C']

def validar_es3d(valor):
    return valor.lower() in ['s', 'n']

def validar_precio(precio):
    return precio.isdigit() and int(precio) > 0

def validar_cupos(cupos):
    return cupos.isdigit() and int(cupos) >= 0

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    codigo = codigo.upper()
    if codigo in peliculas:
        return False
    peliculas[codigo] = [titulo, genero, int(duracion), clasificacion.upper(), idioma, es_3d]
    cartelera[codigo] = [int(precio), int(cupos)]
    return True

def eliminar_pelicula(codigo):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        peliculas.pop(codigo)
        cartelera.pop(codigo)
        return True
    return False



def menu():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por género")
        print("2. Búsqueda de películas por rango de precio")
        print("3. Actualizar precio de película")
        print("4. Agregar película")
        print("5. Eliminar película")
        print("6. Salir")
        print("=====================================")

        opcion = leer_opcion()

        if opcion == 1:
            genero = input("Ingrese género a consultar: ")
            cupos_genero(genero)

        elif opcion == 2:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                busqueda_precio(p_min, p_max)
            except ValueError:
                print("Debe ingresar valores enteros")

        elif opcion == 3:
            while True:
                codigo = input("Ingrese código de película: ")
                try:
                    nuevo_precio = int(input("Ingrese nuevo precio: "))
                    if actualizar_precio(codigo, nuevo_precio):
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                except ValueError:
                    print("Debe ingresar un valor entero positivo")
                repetir = input("¿Desea actualizar otro precio (s/n)?: ")
                if repetir.lower() == "n":
                    break

        elif opcion == 4:
            codigo = input("Ingrese código de película: ")
            titulo = input("Ingrese título: ")
            genero = input("Ingrese género: ")
            duracion = input("Ingrese duración (minutos): ")
            clasificacion = input("Ingrese clasificación: ")
            idioma = input("Ingrese idioma: ")
            es_3d_input = input("¿Es 3D? (s/n): ")
            precio = input("Ingrese precio: ")
            cupos = input("Ingrese cupos: ")

            if not validar_codigo(codigo):
                print("Código inválido o ya existe")
            elif not validar_texto(titulo):
                print("Título inválido")
            elif not validar_texto(genero):
                print("Género inválido")
            elif not validar_duracion(duracion):
                print("Duración inválida")
            elif not validar_clasificacion(clasificacion):
                print("Clasificación inválida")
            elif not validar_texto(idioma):
                print("Idioma inválido")
            elif not validar_es3d(es_3d_input):
                print("Valor de 3D inválido")
            elif not validar_precio(precio):
                print("Precio inválido")
            elif not validar_cupos(cupos):
                print("Cupos inválidos")
            else:
                es_3d = True if es_3d_input.lower() == 's' else False
                if agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
                    print("Película agregada")
                else:
                    print("El código ya existe")

        elif opcion == 5:
            codigo = input("Ingrese código de película: ")
            if eliminar_pelicula(codigo):
                print("Película eliminada")
            else:
                print("El código no existe")

        elif opcion == 6:
            print("Programa finalizado.")
            break


menu()
