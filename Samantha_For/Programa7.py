#Programa7
positivos=0
negativos=0
for i in range(1,21):
    num=int(input(f"Ingrese un numero{i}:"))
    if num>0:
        positivos+=1
    elif num<0:
        negativos+=1
print("Cantidad de numeros positivos:",positivos)
print("Cantidad de numeros negativos:",negativos)