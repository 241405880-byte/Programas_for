#Programa9
nom = [
    "Samantha","Sandra","Brenda","Sofia","Oscar",
    "Mailo","Alexis","Dulce","Alejandra","Rubi",
    "Valeria","Diego","Fernanda","Luis","Carolina"
]

tel = [
    "3412405943","3411768453","3413069740","3418782456","3411560907",
    "3411246930","3411466714","3411584399","3413306324","3412167929",
    "3412456789","3412678901","3412890123","3412109876","3412345678"
]

corr = [
    "samantha@gmail.com","sandra@gmail.com","brenda@gmail.com","sofia@gmail.com","oscar@gmail.com",
    "mailo@gmail.com","alexis@gmail.com","dulce@gmail.com","alejandra@gmail.com","rubi@gmail.com",
    "valeria@gmail.com","diego@gmail.com","fernanda@gmail.com","luis@gmail.com","carolina@gmail.com"
]

print("DIRECTORIO DE CONTACTOS")
print("-" * 60)

for i in range(15):
    print(f"{i+1}. {nom[i]} | {tel[i]} | {corr[i]}")