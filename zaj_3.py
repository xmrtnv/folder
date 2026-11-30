# #zad 1

# n = int(input())

# for i in range(1, n+1):
#     print(i)

# liczba = 1
# while liczba <= n:
#     print(liczba)
#     liczba = liczba + 1


# #zad 2

# n = int(input())
# print("------------")
# while n >= 0:
#     print(n)
#     n = n - 1
# print("Start!") 



# # #zad 3
# n = int(input())
# print("-------------------")
# for i in range (1, n+1):
#     if i%2 == 0:
#         print(i)


# #zad 4

# n = int(input())
# print("--------------")
# for i in range(1, n+1):
#     print(i*"#")

##rozszerzone
# n = int(input())
# for i in range(1, n+1):
#     for w in range (i):
#         print('#', end="")
#     print()


# # zad 5

# n = int(input())
# print("---------------")

# suma = 0
# for i in range (1, n+1):
#     suma = suma + i
# print(suma)


# #zad 6

# n = int(input())

# suma = 0
# lista = []
# while n != 0:
#     suma = suma + n
#     n = int(input())
#     lista.append(n)
# print(f"Suma: {suma}")
# print(f"Liczba wartości: {len(lista)}")

## lub 

# n = int(input())

# suma = 0
# liczba = 0

# while n != 0:
#     suma = suma + n
#     n = int(input())
#     liczba = liczba +1
# print(f"Suma: {suma}")
# print(f"Liczba wartości: {liczba}")


# #Zad 7
# n = int(input("Liczba studentów: "))
# suma = 0

# for i in range(n):
#     wynik = int(input("Wynik: "))
#     while wynik < 0 or wynik > 100:
#         print("Niepoprawny wynik")
#         wynik = int(input("Wynik: "))

#     if wynik > 0 or wynik <= 100:
#         suma = suma + wynik
# print(suma)



#Zad 8
# n = int(input())
# liczba = 0 
# for i in range(1, n+1):
#     licznik = 0
#     print(f"Podaj kwadrat liczby {i}")
#     odp = int(input())
#     if odp != i**2:
#         licznik = licznik + 1
#         print("Niepoprawna odpowiedź")
#         while licznik < 3:
#             odp = int(input())
#             if odp != i**2:
#                 licznik = licznik + 1
#                 print("Niepoprawna odpowiedź")
#             else:
#                 licznik = 3
#                 liczba = liczba + 1
#                 print("Poprawna odpowiedź")
#     else: 
#         print("Poprawna odpowiedź")
#         liczba = liczba + 1
# print(f"Liczba poprawnych: {liczba}")

## lub krócej
# n = int(input())
# liczba = 0

# for i in range(1, n + 1):
#     print(f"Podaj kwadrat liczby {i}")
#     licznik = 0
#     odp = None  

#     while licznik < 3 and odp != i * i:
#         odp = int(input())
#         licznik = licznik + 1
#         if odp == i * i:
#             print("Poprawna odpowiedź")
#             liczba = liczba + 1
#         else:
#             print("Błędna odpowiedź")

# print(f"Liczba poprawnych: {liczba}")



