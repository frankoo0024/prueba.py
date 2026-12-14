albumes = {
        'AL001': ['Tierra y Mar','Los porteños', 'rock', 2018,
    'SonidoSur', True],
        'AL002': ['Noche Eterna', 'Dark Room', 'Metal', 2020,
    'NightLabel', False],
        'AL003': ['Pop Hits 2022', 'Varios', 'Pop', 2022,
    'GlobalBeats',False],
        'AL004': ['Alma Latina', 'C. Reyes', 'Salsa', 2019,
    'RitmoVivo',True],
        'AL005': ['Jazz en casa', 'The Blue Trio', 'Jazz', 2021,
    'BlueNote', False],
        'AL006': ['Electronica 5.0', 'Dj Phantom', 'Electronica', 2023,
    'WaveSound', False], 
    }

precios = {
    'AL001': [8500, 12],
    'AL002': [12000, 5],
    'AL003': [7000, 20],
    'AL004': [9500, 4],
    'AL005': [11000, 7],
    'AL006': [10500, 9]
}

def leer_opcion():
    print("============= MENÚ PRINCIPAL ==============")
    print("1.-Copias por género")
    print("2.-Búsqueda de álbunes por rango de precios..")
    print("3.-Actulizar precios de álbum")
    print("4.-Agregar álbum")
    print("5.-Eliminar álbum")
    print("6.- Salir")
    print("===========================================")

def menu_catalago():
    print("====== SELECCIONA UNA OPCION DEL MENU ======")
    print("1.- ARTISTA")
    print("2.- TITULO")
    print("3.- GENERO")
    print("4.- AÑO LANZAMIENTO")
    print("5.- SALIR")
    print("============================================")

def copias_genero():
    genero = input("Ingrese genero: ").lower()
    codigo = 0
    for canciones in albumes:
        if albumes[canciones][2].lower() == genero:
            codigo = codigo + precios[canciones][1]
    print("Total de copias:", codigo)

def busqueda_album():
    valor_entrada_minimo = int(input("Ingrese precio minimo: "))
    valor_entrada_maximo = int(input("Ingrese precio maximo: "))
    encontrados = []
    for valor in precios:
        if precios[valor]=[0] >= valor_entrada_minimo and precios[valor][0] <= valor_entrada_maximo:
            if precios[valor][1] > 0:
                texto = albumes[valor][1] + " - " + albumes[valor][0]
                encontrados.append(texto)
    if len(encontrados) == 0:
        print("No hay albunes en ese rango")
    else:
        encontrados()
        print("Albunes encontrados:", encontrados)

def Actulizar_precios_álbum():
    seguir = 's'
    while seguir == 's':
        codigo = input("Ingresar codigo para verificar: ").upper()
        if codigo in precios:
            p = int(input("Ingrese nuevo precio por favor:.. "))
            precios[codigo][0] = p
            print("Precio actualizado")
        else:
            print("El codigo no existe")
        seguir = input("¿Desea actualizar otro precio (s/n)? ").lower()

def agregar_album():
    print("Agregar algum")
    cod = input("Ingrese codigo: ").upper()
    if cod albumes:
        print("Ya existe ese codigo")
        else:
            titulo = input("Ingrese el titulo...")
            artista = input("Ingrese el artista...")
            genero = input("Ingrese el genero...")
            año_lanzamiento = int(input("Ingrese el año de lanzamiento..."))
            sello = input("Ingrese sello...")
            nac = input("Es nacional (si/no)? ").lower()
            if nac == "si":
                es_nacional = True
            else:
                es_nacional = False
        