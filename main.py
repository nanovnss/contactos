#1 = informacion de los contactos
#2 = historial de llamadas
#3 = salir
#4 = error

from contactos import historial
from contactos_inf import contactos_inf

def menu():
    print("Bienvenido a la agenda de contactos")
    print("1. Informacion de los contactos")
    print("2. Historial de llamadas")
    print("3. Salir")
    #esto fue lo que falto en la verison 1.0
def main():
    while True:
        menu()
        option = input("Elige una opcion")

        if option== "1":
            contactos_inf ()   #faltaron los parentesis en la version 1.0

        elif option == "2": 
            historial()

        elif option == "3":
            break

        else: 
            print("Opcion invalida, por favor seleccione otra")

if __name__ == "__main__":
    main()

    