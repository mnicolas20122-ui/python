l1= list([1,2,3,4,5])
l2= list([10,9,4,7,6,5])  
for e in l1:
    if e in l2:
     print("El elemento {} está en ambas listas".format(e))