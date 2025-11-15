# Zad. 9:
# Napisz kalkulator, który wyświetli wyniki dodawania, odejmowania, mnożenia, dzielenia
# i potęgowania 2 liczb podanych przez użytkownika.

value_A = float(input("Podaj pierwszą wartość : "))
operator = (input("Podaj operator działania :"))
value_B = float(input("Podaj drugą wartość : "))

if operator == "+":
    calculation = value_A + value_B
elif operator == "-":
    calculation = value_A - value_B
elif operator == "*":
    calculation = value_A * value_B
elif operator == "/":
    calculation = value_A / value_B
elif operator == "**":
    calculation = value_A ** value_B
else:
    calculation = "Nieznany operator"


print(f"Wynik: {calculation}")