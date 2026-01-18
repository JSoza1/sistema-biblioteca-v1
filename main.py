# Inicializo variables
menu_opciones = ["1. Ingresar títulos (sin ejemplares)",
                 "2. Ingresar ejemplares",
                 "3. Mostrar catálogo", 
                 "4. Consultar disponibilidad", 
                 "5. Listar agotados",
                 "6. Agregar título (con ejemplares)", 
                 "7. Actualizar ejemplares (préstamo/devolución)", 
                 "8. Eliminar título",
                 "9. Salir"]

titulos = []
ejemplares = []

# Inicio bucle principal
while True:
    print("=============== Menú ===============")
    # Inicio bucle - se recorre el array del menú y se muestra en consola su contenido
    for opcion in menu_opciones:
        print(opcion)

    print("====================================")
    # Solicitud y asignacion de valor a variable
    opcion_ingresada = input("Ingrese una opción: ")

    # Inicio condicional match case
    match opcion_ingresada:
        case "1": # Ingresar títulos (sin ejemplares)

            print("==== Ingresar títulos (sin ejemplares) ====")

            # Solicitud y asignacion de valor a variable
            titulo = input("Ingrese un título: ")
            # Validación de título repetido o en blanco
            while titulo in titulos or titulo == "":
                print("=============================================")
                print("Título repetido o en blanco. Vuelva a intentarlo")
                titulo = input("Ingrese un título: ")

            # Mensaje final
            print(f"Título ingresado: {titulo}")

            # Agregado de título al array "titulos" y 0 al array "ejemplares" segun la posicion del nuevo título
            titulos.append(titulo)
            posicion = titulos.index(titulo)
            ejemplares.insert(posicion, 0)

        case "2": # Ingresar ejemplares

            print("============= Ingresar ejemplares =============")

            # Validación de existencia de títulos
            if not titulos:
                print("No hay títulos ingresados, por lo tanto no se pueden agregar cantidad de ejemplares")
                continue
            
            # Inicio de bucle para mostrar títulos
            for i, titulo in enumerate(titulos):     
                print(f"{i + 1}. {titulo}")

            # Solicitud y asignacion de valor a variable
            posicion = input("Ingrese el numero del título para actualizar ejemplares: ")

            # Inicio condicional si el valor es un numero
            if posicion.isdigit():
                posicion = int(posicion) - 1

                # Validacion de número positivo y dentro del rango actual de títulos
                while posicion < 0 or posicion >= len(titulos):
                    print("Posición invalida. Vuelva a intentarlo")
                    nueva_posicion = input("Ingrese el numero del título para asignar ejemplares: ")
                    if nueva_posicion.isdigit():
                        posicion = int(nueva_posicion) - 1
                    else:
                        print("Ingreso inválido. Debe ingresar un número entero positivo.")
                        continue

                # Solicitud y asignacion de valor a variable
                cantidad = input("Ingrese la cantidad de ejemplares: ")

                # Inicio condicional si el valor es un numero
                if cantidad.isdigit():
                    cantidad = int(cantidad)
                    ejemplares[posicion] += cantidad
                    print(f"Ejemplares disponibles actualmente en {titulos[posicion]}, {ejemplares[posicion]}")           
                else:
                    print("=====================================")
                    print("Ingreso inválido. Debe ingresar un número entero positivo.")
                    
            else:
                print("============================================")
                print("Ingreso invalido. Debe ingresar el número del título para asignar ejemplares") 

        case "3": # Opción de Mostrar catálogo

            print("============ Catalogo ============")
            # Validación de existencia de títulos
            if not titulos:
                print("No hay títulos ingresados, no hay nada para mostrar")
                continue

            # Inicio de bucle para mostrar títulos y ejemplares
            for i in range(len(titulos)):
                print(f"Título: {titulos[i]} | Ejemplares: ({ejemplares[i]})")

        case "4": #Opción de Consultar disponibilidad

            print("===== Consulta de disponibilidad =====")

            # Validación de existencia de títulos
            if not titulos:
                print("No hay títulos, no hay nada para buscar")
                continue

            # Inicio bucle
            while True:
                # Solicitud y asignacion de valor a variable
                titulo_consultado = input("Ingrese un título para ver su disponibilidad: ").lower()

                # Validación de string vacio
                if titulo_consultado == "":
                    print("No ingresó nada. Vuelva a intentarlo.")
                    continue

                # Bandera
                encontrado = False

                # Inicio bucle - Se recorre el array de titulos buscando coincidencia con el título consultado
                for titulo in titulos:
                    if titulo_consultado == titulo.lower():
                        # Se guarda la posicion, para dar la cantidad de ejemplares equivalentes
                        posicion = titulos.index(titulo)
                        print(f"El título: {titulo} se encuentra actualmente con ({ejemplares[posicion]}) ejemplares")
                        encontrado = True
                        break

                if not encontrado:
                    print(f"El título '{titulo_consultado}' no fue encontrado.")
                
                # Solicitud y asignacion de valor a variable
                opcion4 = input("¿Desea consultar otro título? S = Sí / N = No: ").lower()

                # Si el ingreso es distinto de "s" se vuelve al menú principal
                if opcion4 != "s":
                    print("Volviendo al menú principal")
                    break

        case "5": #Listar agotados 

            print("========= Lista de agotados =========")

            # Validación de existencia de títulos
            if not titulos:
                print("No existen títulos ingresados, se deben ingresar titulos previamente")
                continue
            
            # Bandera
            agotados = False

            # Inicio bucle - se buscan ejemplares en 0
            for ejemplar_cantidad in ejemplares:
                if ejemplar_cantidad == 0:
                    agotados = True
                    break
              
            # Inicio condicional / bucle - en caso de encontrar ejemplares en 0
            if agotados:
                # Se recorre cada titulo en array de titulos
                for titulo in titulos:
                    # Se guarda el indice de cada titulo en la variable posición
                    posicion = titulos.index(titulo)
                    # Si en el array de ejemplares el valor es igual a 0, se imprime el titulo que este en esa posicion
                    if ejemplares[posicion] == 0:
                        print(f"El título {titulo} esta agotado")

            else:
                print("No existen titulos agotados actualmente")

        case "6": #Agregar título (con ejemplares)

            print("==== Agregar título (con ejemplares) ====")

            # Solicitud y asignacion de valor a variable
            titulo_nuevo = input("Ingrese un título: ")
            # Validación de título repetido o en blanco
            while titulo_nuevo in titulos or titulo_nuevo == "":
                print("=============================================")
                print("Título repetido o en blanco. Vuelva a intentarlo")
                titulo_nuevo = input("Ingrese un título: ")

            print("================================")
            # Solicitud y asignacion de valor a variable
            cantidad = input(f"Ingresar la cantidad de ejemplares para {titulo_nuevo}: ")

            # Inicio de bucle para validar si la cantidad ingresada es un digito
            while not cantidad.isdigit():
                cantidad = input(f"Ingrese un número de ejemplares para {titulo_nuevo}: ")
            
            # Conversion de string a int
            cantidad = int(cantidad)
            
            # Agregado de título al array "titulos" 
            titulos.append(titulo_nuevo)
            # Posición del titulo en variable
            posicion = titulos.index(titulo_nuevo)
            # Se agrega la cantidad de ejemplares al array "ejemplares" en el indice equivalente al titulo nuevo
            ejemplares.insert(posicion, cantidad)

            # Mensaje final
            print("=======================================")
            print(f"Nuevo título ingresado ({titulo_nuevo}), con la cantidad de ({cantidad}) ejemplares")

        case "7": #Actualizar ejemplares (préstamo/devolución)

            print("======= Actualización de ejemplares =======")
    
            # Validación de existencia de títulos
            if not titulos:
                print("No existen títulos ingresados, se deben ingresar titulos previamente")
                continue

            # Inicio de bucle para mostrar títulos
            for i, titulo in enumerate(titulos): 
                print(f"{i + 1}. {titulo}")

            print("===========================================")
            # Solicitud y asignacion de valor a variable
            posicion = input("Ingrese el numero del título para actualizar ejemplares: ")

            # Inicio condicional si el valor es un numero
            if posicion.isdigit():
                posicion = int(posicion) - 1

                # Validacion de número positivo y dentro del rango actual de títulos
                while posicion < 0 or posicion >= len(titulos):
                    print("Posición invalida. Vuelva a intentarlo")
                    nueva_posicion = input("Ingrese el numero del título para actualizar ejemplares: ")
                    if nueva_posicion.isdigit():
                        posicion = int(nueva_posicion) - 1
                    else:
                        print("Ingreso inválido. Debe ingresar un número entero positivo.")
                        continue

                # Solicitud y asignacion de valor a variable
                opcion7 = input("Ingrese (P) para prestamos o (D) para devoluciones: ").lower()

                # Validación de opción ingresada
                while opcion7 != "p" and opcion7 != "d":
                    print("Opcion invalida. Ingrese (P) para prestamos o (D) para devoluciones")
                    opcion7 = input("Ingrese (P) para prestamos o (D) para devoluciones: ").lower()

                # Inicio condicional
                if opcion7 == "p":
                    if ejemplares[posicion] > 0:
                        ejemplares[posicion] -= 1
                        print(f"Prestamo realizado, {titulos[posicion]} ahora dispone de {ejemplares[posicion]} ejemplares")
                    else:
                        print(f"{titulos[posicion]} no tiene ejemplares disponibles para prestar")
    
                elif opcion7 == "d":
                    ejemplares[posicion] += 1
                    print(f"Se ha realizado la devolución, {titulos[posicion]} ahora dispone de {ejemplares[posicion]} ejemplares")

            else:
                print("============================================")
                print("Ingreso invalido. Debe ingresar el número del título para actualizar ejemplares") 

        case "8": # Eliminar título
            
            print("========= Eliminar título =========")

            # Validación de existencia de títulos
            if not titulos:
                print("No existen títulos ingresados para eliminar")
                continue

            # Inicio de bucle para mostrar títulos
            for i, titulo in enumerate(titulos):     
                print(f"{i + 1}. {titulo}")
            
            # Solicitud y asignacion de valor a variable
            posicion = input("Ingrese el numero del título para eliminar: ")

            # Inicio condicional si el valor es un numero
            if posicion.isdigit():
                posicion = int(posicion) - 1

                # Validacion de número positivo y dentro del rango actual de títulos
                while posicion < 0 or posicion >= len(titulos):
                    print("Posición invalida. Vuelva a intentarlo")
                    nueva_posicion = input("Ingrese el numero del título para eliminar: ")
                    if nueva_posicion.isdigit():
                        posicion = int(nueva_posicion) - 1
                    else:
                        print("Ingreso inválido. Debe ingresar un número entero positivo.")
                        continue
                
                # Se guarda el título eliminado para mostrarlo en mensaje
                titulo_eliminado = titulos.pop(posicion)
                # Se elimina la cantidad de ejemplares correspondiente al título
                ejemplares.pop(posicion)
                
                print(f"El título '{titulo_eliminado}' ha sido eliminado correctamente")
                print("======================================")

            else:
                print("============================================")
                print("Ingreso invalido. Debe ingresar el número del título") 

        case "9":
            # Salida del bucle y finalización del programa
            print("¡Programa finalizado!")
            break

        case _:
            print("====================================")
            print("Opción invalida. Vuelva a intentarlo")