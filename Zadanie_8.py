import math

#Zadanie 8
#Narysuj schemat blokowy algorytmu i napisz program rozwiązywania ro wnania
#kwadratowego ax2 + bx + c = 0, gdzie a, b i c są wspo łczynnikami podawanymi przez
#uzytkownika
a=int(input("Podaj wartość a : "))
b=int(input("Podaj wartość b : "))
c=int(input("Podaj wartość c : "))
delta = b**2 - 4*a*c
print(f"delta jest rówan = {delta}")
if delta < 0:
    print("Równanie nie ma rozwiązań w zbiorze liczb rzeczywistych.")
else:
    sqrt_delta = math.sqrt(delta)
    x_1 = (-b - sqrt_delta) / (2*a)
    x_2 = (-b + sqrt_delta) / (2*a)
    print(f"x1 = {x_1}")
    print(f"x2 = {x_2}")
    print(f"∆ = {sqrt_delta}")
