# #Zadanie 1

# imie = input("Podaj imię: ")
# wiek = input("Podaj wiek: ")
# wiek_za_rok = int(wiek) + 1
# print(f"Dzień dobry {imie}! Twój wiek za rok to: {wiek_za_rok}")


# #Zadanie 2

# cena = float(input("Cena: "))
# liczba = int(input("Liczba sztuk: "))
# koszt = cena*liczba
# print(f"Koszt zakupu: {koszt} zł")


# #Zadanie 3
# a = int(input("a = "))
# b = int(input("b = "))

# print(a > b)

# #lub

# if a > b:
#     print(True)
# else:
#     print(False)

# # #Zadanie 4
# liczba = int(input("Podaj liczbę: "))
# if liczba%2 == 0:
#     print("Parzysta")
# else:
#     print("Nieparzysta")

# #Zadanie 5
# punkty = float(input("Liczba punktów: "))
# brak = 10 - punkty
# if punkty >= 10:
#     print("Zaliczone")
# else:
#     print(f"Niezaliczone, brakuje {brak} pkt")


# #Zadanie 6
# a = float(input("a = "))
# b = float(input("b = "))

# if b != 0:
#     print(f"Iloraz: {a/b}")
# else:
#     print("Nie można dzielić przez zero")

#zadanie 7

n = int(input("n = "))

if n >= 0:
    for i in range(n):
        print(f"Python {2**i}")