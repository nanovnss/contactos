ARCHIVO_LLAMADAS = "Llamadas.txt"
def historial():
    try: 
        print("\nHistorial de llamadas")
        with open (ARCHIVO_LLAMADAS, "r") as archivo:  #no lleva comillas,es una funcion
            llamadas = archivo.readlines()
            if llamadas:
                for i, llamadas in enumerate(llamadas, start =1):
                    print(f"{i}. {llamadas.strip()}")
            else:
                 print("Aun no tienes llamadas")
    except FileNotFoundError:
        print("Todavia no tienes historial")

        # 