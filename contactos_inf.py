# Versión 1.0, tardado
# def contactos_inf():
#     Daniel = {"Nombre completo": "Daniel Flores", "numero": "3331848586"}
#     print(Daniel)
#     Georgina = {"Nombre completo": "Georgina Camacho", "numero": "3331888451"}
#     print(Georgina)
#     Monica = {"Nombre completo": "Monica Reyes", "numero": "3312614792"}
#     print(Monica)


def contactos_inf():
    contactos = [
        {
            "Nombre completo": "Daniel Flores",
            "Número": "3331848586"
        },
        {
            "Nombre completo": "Georgina Camacho",
            "Número": "3331888451"
        },
        {
            "Nombre completo": "Monica Reyes",
            "Número": "3312614792"
        }
    ]

    print("\n===== CONTACTOS =====")

    for contacto in contactos:
        print(f"Nombre: {contacto['Nombre completo']}")
        print(f"Número: {contacto['Número']}")
        print("-" * 30)

        

# version 2.0, más rápido y organizado, con un for para imprimir los contactos

