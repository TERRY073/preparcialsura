#Entradas del sistema
nombre_usuario=input("Digita tu nombre")
correo_usuario=input("Digita tu correo")
contraseña_usuario=input("Digita tu contraseña")
ciudad_usuario=input("Digita tu ciudad")
edad_usuario=int(input(Digita tu edad))

CORREO_BD="prueba@gmail.com"
CONTRASEÑA_BD="admin123"

#condicional en python
if(correo_usuario==CORREO_BD and contraseña_usuario==CONTRASEÑA_BD):
    print("Bienvenido AL SISTEMA ")
else:
    print("FALLAMOS EN TU AUTENTICACION")        