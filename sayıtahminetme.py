import random
sayi=random.randint(1,100)
#print(sayi)
sayac=0
while True:
    tahmin=int(input("sayıyı tahmin et"))
    sayac+=1
    if tahmin>sayi:
       print ("sayıyı küçültün")
    elif tahmin<sayi:
           print("sayıyı büyültün")
    else:
        print("bravoooooo")
        print(sayac,"denemede buldun iyyeah")