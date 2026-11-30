
# #Zad 1
# liczby = [4, 7, 2, 9]
# print(f"{len(liczby), liczby[0], liczby [-1]}")
# liczby[1] = 10
# print(liczby)


# #Zad 2 
# lista = []
# n = int(input())

# for i in range(n):
#     liczba = int(input())
#     if liczba == 0:
#         break
#     lista.append(liczba)

# if len(lista) == n:
#     print("Elementy listy:")
#     for el in lista:
#         print(el)

# #Zad 3
# n = int(input())
# lista = []
# for i in range(n):
#     liczba = int(input())
#     lista.append(liczba)

# suma = 0
# for el in lista:
#     suma = suma + el
# print(f"Suma: {suma}")
# srednia = suma/len(lista)
# print(f"Średnia: {srednia}")


# #Zad 4
# n = int(input())
# lista = []
# for i in range(n):
#     liczba = int(input())
#     lista.append(liczba)
# print(lista)

# dodatnie = []
# for el in lista:
#     if el > 0:
#         dodatnie.append(el)
# print(dodatnie)
# print(f"Liczba dodatnich: {len(dodatnie)}")


# #Zad 5

# n = int(input())
# lista = []
# for i in range(n):
#     liczba = int(input())
#     lista.append(liczba)

# najw = lista[0]
# for i in range(len(lista)):
#     if lista[i]>najw:
#         najw = lista[i]
# print(f"Największa: {najw}")



# #zad 6

# lista = []
# suma = 0
# zal = 0
# n = int(input("Liczba studentow: "))

# for i in range(n):
#     wynik = int(input("Wynik: "))
#     while wynik > 100 or wynik < 0:
#         print("Niepoprawny wynik")
#         wynik = int(input("Wynik: "))

#     if wynik <= 100 or wynik > 0:
#         lista.append(wynik)
# print(f"Wyniki: {lista}")

# for el in lista:
#     suma += el
#     if el >= 50:
#         zal += 1

# srednia = suma/len(lista)
# print(f"Średnia: {srednia}")
# print(f"Liczba zaliczeń: {zal}")



# #Zad 7
# n = int(input())
# lista = []
# nowa = []
# for i in range(n):
#     liczba = int(input())
#     lista.append(liczba)

# szukana = int(input())
# for i in range(len(lista)):
#     if lista[i] == szukana:
#         print(f"Indeks: {i}")
#         nowa.append(i)
# if len(nowa) == 0:
#     print("Nie znaleziono")