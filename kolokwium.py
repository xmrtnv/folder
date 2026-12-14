
# #Zadanie 1
# a = float(input())
# b = float(input())

# if b != 0:
#     print(f"{a/b}")
# else:
#     print("Nie można dzielić przez zero")


# #Zadanie 2
# n = int(input())
# suma = 0

# for i in range(1, n+1):
#     if i%2 != 0:
#         suma += i
# print(suma)


# #Zadanie 3
# n = int
# suma = 0
# liczba_wartości = 0

# while n != -1:
#     n = int(input())
#     if n!= -1:
#         suma += n
#         liczba_wartości += 1
# print(f"Suma: {suma}")
# print(f"Liczba wartości: {liczba_wartości}")


# #Zadanie 4
# n = int(input())
# lista = []

# for i in range(n):
#     liczba = int(input())
#     lista.append(liczba)

# najmniejsza = lista[0]
# indeks = 0

# for i, el in enumerate(lista):
#     if el < najmniejsza:
#         najmniejsza = el
#         indeks = i
# print(f"Najmniejsza: {najmniejsza}")
# print(f"Idneks: {indeks}")


# # #Zadanie 5
# n = int(input())
# lista = []

# for i in range(n):
#     wynik = int(input())
#     while wynik < 0 or wynik > 100:
#         print("Niepoprawny wynik")
#         wynik = int(input())
#     if wynik >= 0 or wynik <= 100:
#         lista.append(wynik)

# p = int(input())
# ilosc = 0
# suma = 0

# if p >=0 or p<= 100:
#     for el in lista:
#         if el < p:
#             ilosc += 1
#             suma += el
# print(f"Wyniki: {lista}")
# print(f"Poniżej progu: {ilosc}")
# print(f"Suma poniżej progu {suma}")



