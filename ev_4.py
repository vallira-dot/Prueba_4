fortificados = []
iluminados = []
stock_maximo = 500


def validar_codigo(codigo):
    if len(codigo) < 5:
        return False
    mayusculas = sum(1 for c in codigo if c.isupper())
    numeros = sum (1 for c in codigo if c.isdigit())
    if mayusculas < 3:
        return False
    if numeros < 1:
        return False
    if " " in codigo:
        return False
    return False


    

def comprar_fortificados():
    if len(fortificados) >= stock_maximo:
        print("No hay entradas disponibles para los fortidicados")
        return
    print("Compra de entrada: LOS FORTIFICADOS")
    nombre = input("Ingrese nombre del comprador: ") .strip()
    for e in fortificados:
        if e[nombre].lower() == nombre.lower():
            print("Este comprador ya tiene una entrada registrada")
            return
    tipo = (input("Ingrese tipo de entrada (G/V) ")).strip().upper()
    if tipo not in ["G","V"]:
            print("Tipo de entrada invalido. deber ser G O V") 
            return
    while True:
        codigo = int("Ingrese codigo de confirmacion") .strip()
        if validar_codigo(codigo):
            print("Codigo valido")
            break
        else:
            print("Codigo no valido, intente otra vez")
    fortificados.append({"nombre": nombre, "tipo": tipo, "codigo": codigo,})
    print(f"Entrada registrada con exito para los fortificados ")

def comprar_iluminados():
    if len(iluminados) >= stock_maximo:
        print("No hay entradas disponibles para los iluminados")
        return
    
    print("\n--- COMPRA DE ENTRADA: LOS ILUMINADOS ---")
    nombre = input("Ingrese nombre del comprador: ").strip()

    for e in iluminados:
        if e[nombre].lower()==nombre.lower():
            print("Este comprador ya tiene una entrada registrada ")
            return
    tipo = input("Ingrese tipo de entrada (CV/PAL): ") .strip().upper()
    if tipo not in ["CV","PAL"]:
        print("Tipo de entrada invalido. debe ser CV O PAL")
        return
    
    codigo = input("Ingrese codigo de confirmacion ") .strip()

    iluminados.append({"nombre": nombre, "tipo": tipo, "codigo": codigo,})
    print(f"Entrada registrada con exito para los iluminados")

def mostrar_stock():
    print("\n--- Stock DE ENTRADAS ---")
    restantes_fortificados = stock_maximo - len(fortificados)
    restantes_iluminados = stock_maximo - len(iluminados)
    print(f"Entradas disponibles para los fortificados: {restantes_fortificados}")
    print(f"Entradas disponibles para los iluminados {restantes_iluminados}")
    print("\n destalles de venta:")
    
    print(f"los fortificados: {len(fortificados)} vendidas")
    if fortificados:
        g=sum(1 for e in fortificados if e["tipo"] == "G")

        v = sum(1 for e in fortificados if e["tipo"] == "V")
        print(f"General(G): {g}")
        print(f"Vip(V): {v}")

    print(f"\n Los iluminados: {len(iluminados)} vendidas")
    if iluminados:
        cv=sum(1 for e in fortificados if e["tipo"] == "CV")

        pal = sum(1 for e in fortificados if e["tipo"] == "PAL")
        print(f"Cancha vip (CV): {cv}")
        print(f"Palco (PAL): {pal}")
    
def main():
    while True:
        print("\nTOTEM AUTOSERVICIO CONCIERTOS ROCK AND CHILE")
        print("1.- Comprar entrada a Los fortificados ")
        print("2.- Comprar entrada a Los iluminados ")
        print("3.- Stock de entradas de ambos conciertos ")
        print("4.- Salir")

        opcion = input("Ingrese una opcion ").strip()

        if opcion == "1":
            comprar_fortificados()
        elif opcion == "2":
            comprar_iluminados()
        elif opcion == "3":
            mostrar_stock()
        elif opcion == "4":
            print("\nPrograma terminado...")
            break
        print("Debe ingresar una opcion valida")
        

if __name__ =="__main__":
    main()





        
