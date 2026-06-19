#Necesito crear un programa en python que me permita registrar 5 prendas de vestir

#producto_uno=input("digita el nombre del producto: ")
#producto_dos=input("digita el nombre del producto: ")
#producto_tres=input("digita el nombre del producto: ")
#producto_cuatro=input("digita el nombre del producto: ")
#producto_cinco=input("digita el nombre del producto: ")
#print(f"los productos ingresados fueron{producto_uno},{producto_dos},{producto_tres},{producto_cuatro},{producto_cinco}")

#marca_uno=input("Digite la marca: ")
#marca_dos=input("Digite la marca: ")
#marca_tres=input("Digite la marca: ")

#print(f"Las marcas son: {marca_uno}, {marca_dos}, {marca_tres}")

#necesito crear 1000000 de prendas que tengan
#id
#tipo
#marca
#precio
#estado

#prendas=[]
#for i in range(100):
    #prenda={
        #"id":int(input("Digita id: ")),
        #"tipo":input("Digita el tipo de prenda: "),
        #"marca":input("Digita la marca de la prenda: "),
        #"precio": int(input("Digita el precio de la prenda: ")),
        #"estado":input("Digita el estado actual de la prenda: ")
    #}
    #prendas.append(prenda)
#print(prendas)   

prendas=[]
for i in range(100):
    prenda={
        "id":ramdom.randit(1,100),
        "tipo":ramdom.choice(["camiseta", "jean", "pantalon", "correa"]),
        "marca":ramdom.choice(["Arturo calle", "albertovo5", "ardidas"]),
        "precio":ramdom.choice([2500, 30000, 50000]),
        "estado":ramdom.choice(["bueno", "optimo", "regular"])
    }
    prendas.append(prenda)
print(prendas)    