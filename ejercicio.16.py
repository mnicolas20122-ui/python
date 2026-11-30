import random
l=list()
for e in range(10):
    l.extend([random.randint(1,100)])
print(l)
mayor = max(l)
print(mayor)