#Programa8
des=["Taladro","Martillo","Clavos","Serruchos","Destornillador","Llave inglesa","Brocas","Pintura","Cinta metrica","Escalera"]
cant=[3,10,100,7,15,9,30,20,14,3]
pre=[300.00,123.00,1.50,182.00,70.00,221.00,16.00,105.50,50.00,890.500]
for i in range(10):
    total=cant[i]+pre[i]
    print(cant[i],des[i],f"${total:.2f}","total:",f"${total:.2f}")