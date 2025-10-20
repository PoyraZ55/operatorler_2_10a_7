import random
operatorler=["+","-","*","/","**","//"]
operator=random.sample(operatorler,3)
soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10)),operator[2],str(random.randint(1,10))
print(type(soru))
print(soru)
ayirici=" "
soru=ayirici.join(soru)
print(soru)
cevap=int (input("cevabınızı giriniz"))

sonuc=eval(soru)
print(sonuc)
if sonuc==cevap:
    print("tebrikler doğru cevap")
else:
    print(f"yanlış cevap,doğru cevap {sonuc} olacaktı ")