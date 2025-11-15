#Zadanie 5
#Napisz skrypt, który pobiera długości boków prostokąta, a następnie oblicza jego pole i
#obwód oraz wyświetla wyniki na ekranie.

bok_a = int(input("Podaj długość pierwszego boku: "))
bok_b = int(input("Podaj długość drugiego boku: "))
pole = bok_a * bok_b
obwod = 2 * (bok_a + bok_b)

print("Pole prostokąta to " + str(pole) + " a obwód " + str(obwod) )