import random
sayi=random.randint(1,100)
#print(sayi)
while 300==300:
    tahmin=int(input("sayiyi tahmin et:"))

    if tahmin>sayi:
            print("sayinizi küçültün")

    elif tahmin<sayi:
            print("sayinizi arttırın")

    else:
            print("tebrikler doğru sayıyı girdiniz")
            break
            