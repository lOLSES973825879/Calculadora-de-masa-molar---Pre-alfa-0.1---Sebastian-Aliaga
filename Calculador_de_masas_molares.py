#Calculador de masas molares
#Este programa calcula la masa molar de un compuesto químico dado su fórmula molecular.

#Diccionario
diccionario = {"Hidrógeno": 1,
    "Helio": 4,
    "Litio": 7,
    "Berilio": 9,
    "Boro": 11,
    "Carbono": 12,
    "Nitrógeno": 14,
    "Oxígeno": 16,
    "Flúor": 19,
    "Neón": 20,
    "Sodio": 23,
    "Magnesio": 24,
    "Aluminio": 27,
    "Silicio": 28,
    "Fósforo": 31,
    "Azufre": 32,
    "Cloro": 36,
    "Argón": 40,
    "Potasio": 39,
    "Calcio": 40,
    "Escandio": 45,
    "Titanio": 48,
    "Vanadio": 51,
    "Cromo": 52,
    "Manganeso": 55,
    "Hierro": 56,
    "Cobalto": 59,
    "Níquel": 59,
    "Cobre": 64,
    "Zinc": 65,
    "Galio": 70,
    "Germanio": 73,
    "Arsénico": 75,
    "Selenio": 79,
    "Bromo": 80,
    "Kriptón": 84,
    "Rubidio": 85,
    "Estroncio": 88,
    "Itrio": 89,
    "Circonio": 91,
    "Niobio": 93,
    "Molibdeno": 96,
    "Tecnecio": 98,
    "Rutenio": 101,
    "Rodio": 103,
    "Paladio": 106,
    "Plata": 108,
    "Cadmio": 112,
    "Indio": 115,
    "Estaño": 119,
    "Antimonio": 122,
    "Telurio": 128,
    "Yodo": 127,
    "Xenón": 131,
    "Cesio": 133,
    "Bario": 137,
    "Lantano": 139,
    "Cerio": 140,
    "Praseodimio": 141,
    "Neodimio": 144,
    "Prometio": 145,
    "Samario": 150,
    "Europio": 152,
    "Gadolinio": 157,
    "Terbio": 159,
    "Disprosio": 162,
    "Holmio": 165,
    "Erbio": 167,
    "Tulio": 169,
    "Iterbio": 173,
    "Lutecio": 175,
    "Hafnio": 178,
    "Tantalio": 181,
    "Wolframio": 184,
    "Renio": 186,
    "Osmio": 190,
    "Iridio": 192,
    "Platino": 195,
    "Oro": 197,
    "Mercurio": 201,
    "Talio": 204,
    "Plomo": 207,
    "Bismuto": 209,
    "Polonio": 209,
    "Astato": 210,
    "Radón": 222,
    "Francio": 223,
    "Radio": 226,
    "Actinio": 227,
    "Torio": 232,
    "Protactinio": 231,
    "Uranio": 238,
    "Neptunio": 237,
    "Plutonio": 244,
    "Americio": 243,
    "Curio": 247,
    "Berkelio": 247,
    "Californio": 251,
    "Einstenio": 252,
    "Fermio": 257,
    "Mendelevio": 258,
    "Nobelio": 259,
    "Lawrencio": 262,
    "Rutherfordio": 267,
    "Dubnio": 270,
    "Seaborgio": 271,
    "Bohrio": 270,
    "Hassio": 277,
    "Meitnerio": 276,
    "Darmstatio": 281,
    "Roentgenio": 282,
    "Copernicio": 285,
    "Nihonio": 286,
    "Flerovio": 289,
    "Moscovio": 288,
    "Livermorio": 293,
    "Tenesino": 294,
    "Oganesón": 294
    }

#Variables/Listas
Elementos_ingresados = []
Cantidad = []
preguntaE = str
preguntaC = int
fondo_común = []
Bucle = str
Ayuda = int
AyudaB = []

def suma(diccionario, Elementos_ingresados, Cantidad, fondo_común, preguntaE, preguntaC, Bucle, Ayuda, AyudaB):
    #Bucle
    while True:
        #Ejecución
        preguntaE = str(input("Ingrese el elemento: "))
        Elementos_ingresados.append(diccionario.get(preguntaE))
        preguntaC = int(input("Ingrese cantidad del elemento: "))
        Cantidad.append(preguntaC)
        preguntaE = input("Si quiere añadir otro elemento, presione enter, sino, escriba N:")
        
        #Mini - bucle
        if preguntaE != "N":
            preguntaE = str(input("Ingrese el elemento: "))
            Elementos_ingresados.append(diccionario.get(preguntaE))
            preguntaC = int(input("Ingrese cantidad del elemento: "))
            Cantidad.append(preguntaC)
            preguntaE = input("Si quiere añadir otro elemento, presione enter, sino, escriba N:")
        
        #Cálculo
        elif preguntaE == "N":
            Ayuda = len(Elementos_ingresados)
            for i in range(Ayuda):
                fondo_común.append(Elementos_ingresados[i] * Cantidad[i])
            fondo_común = sum(fondo_común)
            print(fondo_común, end= " gr/mol")
            fondo_común = []
            Bucle = str(input("¿Desea realizar otro cálculo? (Si/No): "))
            
            #Reinicio del bucle
            if Bucle == "Si":
                preguntaE = str(input("Ingrese el elemento: "))
                Elementos_ingresados.append(diccionario.get(preguntaE))
                preguntaC = int(input("Ingrese cantidad del elemento: "))
                Cantidad.append(preguntaC)
                preguntaE = input("Si quiere añadir otro elemento, presione enter, sino, escriba N:")
            
            #Salida
            elif Bucle != "Si":
                break
#Func1


suma(diccionario, Elementos_ingresados, Cantidad, fondo_común, preguntaE, preguntaC, Bucle, Ayuda, AyudaB)

