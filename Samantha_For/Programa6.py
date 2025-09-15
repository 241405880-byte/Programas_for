#Programa6
adultos=0
for i in range(1,21):
    edad=int(input("Ingrese su edad: "))
    if edad>=18:
        adultos+=1
print("Cantidad de adultos en el evento:",adultos)