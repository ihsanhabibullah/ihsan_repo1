import math as mt
aritmatika=input("masukan aritmatika(kal,tri): ")
if aritmatika == "kal" :
    def kalkulator(a,b) :    
        return a+b,a-b,a*b,a/b
    penjumlahan,pengurangan,perkalian,pembagian=kalkulator(float(input("masukan bilangan  : ")),float(input("masukan bilangan: ")))
    operator=input("anda ingin operator apa(+,-,*,/): ")
    if operator =="+" :
        print(penjumlahan)
    elif operator =="-" :
        print(pengurangan)
    elif operator =="*" :
        print(perkalian)
    elif operator =="/" :
        print(pembagian)
elif aritmatika == "tri" : 
    trigon=input("masukan trigonnya(sin,cos,tan,pangkat): ")
    if trigon == "sin" :
        sin=mt.sin(float(input("masukan bilangan: ")))
        print(sin)
    elif trigon == "cos" :
        cos=mt.cos(float(input("masukan bilangan: ")))
        print(cos)
    elif trigon == "tan" :
        tan=mt.tan(float(input("masukan bilangan: ")))
        print(tan)
    elif trigon == "pangkat" :
        pangkat=mt.sqrt(input("masukan bilangan: "))
        print(pangkat)