#Zadanie 7
#Narysuj schemat blokowy algorytmu i napisz program rozwiązywania ro wnania
#liniowego ax + b = 0 , gdzie a i b są wspo łczynnikami podawanymi przez uzytkownika.

a = int(input("Podaj wartość a: "))
b = int(input("Podaj wartość b: "))

if a == 0:
    print("A nie może być równe 0")
else:
    x = -b/a
    print(f"Rozwiązanie równania to: {x}")
