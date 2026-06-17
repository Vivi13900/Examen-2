import json

ARCHIVO = "coleccion.json"


# Cargar datos
def cargar_datos():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return []


# Guardar datos
def guardar_datos(coleccion):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(coleccion, archivo, indent=4)


# Agregar elemento
def agregar_elemento(coleccion):
    print("\n--- NUEVO ELEMENTO ---")
    print("1. Libro")
    print("2. Película")
    print("3. Música")

    opcion = input("Seleccione una categoría: ")

    if opcion == "1":
        categoria = "Libro"
    elif opcion == "2":
        categoria = "Película"
    elif opcion == "3":
        categoria = "Música"
    else:
        print("Opción inválida.")
        return

    titulo = input("Título: ")
    autor = input("Autor/Director/Artista: ")
    genero = input("Género: ")
    valoracion = int(input("Valoración (1-100): "))

    elemento = {
        "categoria": categoria,
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "valoracion": valoracion
    }

    coleccion.append(elemento)
    print("Elemento agregado correctamente.")


# Ver elementos
def listar_elementos(coleccion):
    if len(coleccion) == 0:
        print("No hay elementos registrados.")
        return

    print("\n--- COLECCIÓN ---")
    for elemento in coleccion:
        print("-------------------------")
        print("Categoría:", elemento["categoria"])
        print("Título:", elemento["titulo"])
        print("Autor:", elemento["autor"])
        print("Género:", elemento["genero"])
        print("Valoración:", elemento["valoracion"])

    input("\nPresione Enter para continuar...")


# Buscar por título
def buscar_por_titulo(coleccion):
    titulo = input("Ingrese el título a buscar: ")
    encontrados = [
        e for e in coleccion
        if titulo.lower() in e["titulo"].lower()
    ]
    if encontrados:
        print("\n--- RESULTADOS ---")
        for e in encontrados:
            print("-------------------------")
            print("Categoría:", e["categoria"])
            print("Título:", e["titulo"])
            print("Autor:", e["autor"])
            print("Género:", e["genero"])
            print("Valoración:", e["valoracion"])
    else:
        print("No se encontraron resultados.")
    input("\nPresione Enter para continuar...")


# Buscar por autor o género
def buscar_por_autor_genero(coleccion):
    print("\n1. Buscar por autor")
    print("2. Buscar por género")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        termino = input("Ingrese el autor a buscar: ")
        encontrados = [
            e for e in coleccion
            if termino.lower() in e["autor"].lower()
        ]
    elif opcion == "2":
        termino = input("Ingrese el género a buscar: ")
        encontrados = [
            e for e in coleccion
            if termino.lower() in e["genero"].lower()
        ]
    else:
        print("Opción inválida.")
        return

    if encontrados:
        print("\n--- RESULTADOS ---")
        for e in encontrados:
            print("-------------------------")
            print("Categoría:", e["categoria"])
            print("Título:", e["titulo"])
            print("Autor:", e["autor"])
            print("Género:", e["genero"])
            print("Valoración:", e["valoracion"])
    else:
        print("No se encontraron resultados.")
    input("\nPresione Enter para continuar...")


# Editar elemento
def editar_elemento(coleccion):
    titulo = input("Ingrese el título del elemento a editar: ")
    for elemento in coleccion:
        if titulo.lower() == elemento["titulo"].lower():
            print("\n¿Qué desea editar? (deje en blanco para no cambiar)")
            nuevo_titulo = input("Nuevo título: ")
            nuevo_autor = input("Nuevo autor/director/artista: ")
            nuevo_genero = input("Nuevo género: ")
            nueva_valoracion = input("Nueva valoración (1-100): ")

            if nuevo_titulo:
                elemento["titulo"] = nuevo_titulo
            if nuevo_autor:
                elemento["autor"] = nuevo_autor
            if nuevo_genero:
                elemento["genero"] = nuevo_genero
            if nueva_valoracion:
                elemento["valoracion"] = int(nueva_valoracion)

            guardar_datos(coleccion)
            print("Elemento actualizado correctamente.")
            input("\nPresione Enter para continuar...")
            return

    print("No se encontró el elemento.")
    input("\nPresione Enter para continuar...")


# Eliminar elemento
def eliminar_elemento(coleccion):
    titulo = input("Ingrese el título del elemento a eliminar: ")
    for elemento in coleccion:
        if titulo.lower() == elemento["titulo"].lower():
            coleccion.remove(elemento)
            guardar_datos(coleccion)
            print("bro eliminaste el Elemento correctamente.")
            input("\nPresione Enter para continuar...")
            return

    print("bro No se encontró tu elemento.")
    input("\nPresione Enter para continuar...")


# Programa principal
coleccion = cargar_datos()

while True:
    print("""
===========================================
        Administrador de Colección
===========================================
1. Añadir un Nuevo Elemento
2. Ver Todos los Elementos
3. Buscar por Título
4. Buscar por Autor o Género
5. promedio valoraciones 
6. mostrar resultados en pantalla y guardar 
7. Guardar Colección
8.calificacion promedio por categoria
9. Salir
===========================================
""")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        agregar_elemento(coleccion)
    elif opcion == "2":
        listar_elementos(coleccion)
    elif opcion == "3":
        buscar_por_titulo(coleccion)
    elif opcion == "4":
        buscar_por_autor_genero(coleccion)
    elif opcion == "5":
        editar_elemento(coleccion)
    elif opcion == "6":
        eliminar_elemento(coleccion)
    elif opcion == "7":
        guardar_datos(coleccion)
        print(" bro tu Colección a sido guardada correctamente.")
        input("\nPresione Enter para continuar...")
    elif opcion == "8":
        guardar_datos(coleccion)
        print("bro tu Programa a finalizado.")
        break
    else:= se cerró el programa 
        print("Opción inválida.")
        Import json 
        Archivo= "calcular promedio de valoración de cada categoría"
       # cargar datos 
       def cargar_datos():
        try: 
            with open (archivo ,¨r¨,enconding "utf-8¨)as archivo 
                 return json.load (archivo)     
                 except File Not FoundError 
                 return[] 

        def promedio_valoraciones():
          datos= cargar datos ():
           categorías= {
               ¨Libro" :[]
               "pelicula":[]
               ¨Musica¨:[]
               for item in datos :
               categoría= item[¨categoría¨] 
               valoración=item[¨valoración¨] 
                  if categoría in categorías: 
                  categorías [categoría ].append(valoración) 

            promedios = {}
            for categoría ,valoraciones in  categorias.items():
            if len (valoraciones)> 0:
            promedios [categorías] sum(valoraciones)/len(valoraciones)

              else:
                 promedios[categoría]=0 
        print( ¨nPromedio de valoraciones:¨)
              for categoria,promedio in promedios.items():
              print(f"{categoria}:  {promedio:2f}¨)
                    with open(¨promedio_valoraciones.json¨, "w" ,ecoding="utf -8)as archivo:
                    json.dump(promedio,archivo,ensure _ascii=false,indent 
                
                          
                                
    
