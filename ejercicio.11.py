x= input("Pon una palabra palindrome: ")
if x == x[::-1]:
    print("Si es un palindrome")
else:
    print("No es un palindrome")