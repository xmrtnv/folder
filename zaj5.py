# #Zad 1

# imie1 = input("Imię: ")
# punkty1 = int(input("Punkty: "))

# if punkty1 >= 0 and punkty1 <= 54:
#     ocena1 = 2
# if punkty1 >= 55 and punkty1 <= 69:
#     ocena1 = 3
# if punkty1 >= 70 and punkty1 <= 89:
#     ocena1 = 4
# if punkty1 >= 90 and punkty1 <= 100:
#     ocena1 = 5

# imie2 = input("Imię: ")
# punkty2 = int(input("Punkty: "))

# if punkty2 >= 0 and punkty2 <= 54:
#     ocena2 = 2
# if punkty2 >= 55 and punkty2 <= 69:
#     ocena2 = 3
# if punkty2 >= 70 and punkty2 <= 89:
#     ocena2 = 4
# if punkty2 >= 90 and punkty2 <= 100:
#     ocena2 = 5

# imie3 = input("Imię: ")
# punkty3 = int(input("Punkty: "))

# if punkty3 >= 0 and punkty3 <= 54:
#     ocena3 = 2
# if punkty3 >= 55 and punkty3 <= 69:
#     ocena3 = 3
# if punkty3 >= 70 and punkty3 <= 89:
#     ocena3 = 4
# if punkty3 >= 90 and punkty3 <= 100:
#     ocena3 = 5

# print(f"{imie1}: {ocena1}")
# print(f"{imie2}: {ocena2}")
# print(f"{imie3}: {ocena3}")

#Zad 2
# for i in range(3):
#     imie = input("Imię: ")
#     punkty = int(input("Punkty: "))
#     def ocena(punkty):
#         if punkty < 55:
#             return 2
#         if punkty < 70:
#             return 3
#         if punkty < 90:
#             return 4
#         return 5
#     print(f"{imie}: {ocena(punkty)}")


#Zad 3
# imie1 = input("Podaj imię: ")
# imie2 = input("Podaj imię: ")

# def przywitaj(imie):
#     return f"Cześć, {imie}!"

# print (przywitaj(imie1))
# print (przywitaj(imie2))


#Zad 4
# x = int(input())
# def kwadrat(liczba):
#     return liczba**2

# print(kwadrat(x))


#Zad 5

# x = int(input())
# def czy_parzysta(liczba):
#     if liczba%2 == 0:
#         return True
#     else:
#         return False

# wynik = czy_parzysta(x)
# if wynik == True:
#     print("Parzysta")
# else:
#     print("Nieparzysta")


#Zad 6
# n = int(input())
# lista = []
# for i in range(n):
#     x = int(input())
#     lista.append(x)

# def suma_liczb(liczby):
#     suma = 0
#     for el in liczby:
#         suma += el
#     return suma

# print(suma_liczb(lista))

#Zad 7
# n = int(input())
# lista = []
# for i in range(n):
#     x = int(input())
#     lista.append(x)

# def dodatnie(liczby):
#     nowa_lista = []
#     for el in liczby:
#         if el > 0:
#             nowa_lista.append(el)
#     return nowa_lista

# print(lista)
# print(dodatnie(lista))




#Zad 8
# n = int(input())
# lista = []
# def wczytaj_wynik():
#     x = int(input())
#     while x<0 or x>100:
#         print("Niepoprawny wynik")
#         x = int(input())
#     return x

# for i in range(n):
#     lista.append(wczytaj_wynik())
    
# print(f"Wyniki: {lista}")


#Zad 9

n = int(input())
lista = []
def wczytaj_wynik():
    x = int(input())
    while x<0 or x>100:
        print("Niepoprawny wynik")
        x = int(input())
    return x

for i in range(n):
    lista.append(wczytaj_wynik())

def srednia(liczby):
    suma = 0
    for el in liczby:
        suma += el
    srednia = suma/len(liczby)
    return srednia

def liczba_zaliczen(wyniki):
    zal = 0
    for el in wyniki:
        if el >= 50:
            zal += 1
    return zal

print(f"Wyniki: {lista}")
print(f"Średnia: {srednia(lista)}")
print(f"Liczba zaliczeń: {liczba_zaliczen(lista)}")