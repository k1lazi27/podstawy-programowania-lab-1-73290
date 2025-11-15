import math

# Zadanie 1:
#A:
#1:
print(type(1+2)) # <class 'int'>  operator + ->  dodawanie

#2:
print(type(1 + 4.5)) # <class 'float'> operator + -> dodawanie

#3:
print(type(3 / 2)) # <class 'float'> operator / -> dzielenie zmiennoprzecinkowe

#4:
print(type(4 / 2)) # <class 'float'> operator / -> dzielenie zmiennoprzecinkowe

#5:
print(type(3 // 2)) # <class 'int'> operator // -> dzielenie całkowite

#6:
print(type(-3 // 2)) # <class 'int'> operator // -> dzielenie całkowite

#7:
print(type(11 % 2)) # <class 'int'> operator % -> dzielenie modulo (reszta z dzielenia)

#8:
print(type(2 ** 10)) # <class 'int'> operator ** -> potęgowanie

#9:
print(type(8 ** (1/3))) # <class 'float'> operator ** -> float

#B:
#1:
print(int(3.0)) # 3 reprezentuje liczby całkowite dodatnie lub ujemne, bez kropki dziesiętnej

#2:
print(float(3)) # 3.0 reprezentuje liczby rzeczywiste, składające się z liczby całkowitej i dziesiętnej

#3:
print(float("3")) # 3.0  konwersja tekstu "3" na liczbę zmiennoprzecinkową

#4:
print(str(12.4)) # 12.4 konwersja liczby na łańcuch znaków (string)

#5:
print(bool(0)) # False o jest traktowane jako false, 1 jako true

#Zadanie 2
#Do zmiennej o nazwie uczelnia przypisz zdanie Studiuję na WSIiZ, Następnie korzystając z funkcji print() wydrukuj ten tekst do konsoli.

uczelnia = "Studiuję na WSIiZ"

print(uczelnia)

#Zadanie 3
#Podane są poniższe zmienne:
#imię = 'Jan'
#wiek = 20
#wzrost = 178
#Wykorzystując funkcję print() oraz podane zmienne wydrukuj poniższy tekst do konsoli.
#Nazywam się Jan i mam 20 lat.
#Mój wzrost to 178 cm.

imię = "Jan"
wiek = 20
wzrost = 178

print("Nazywam się " + imię + "i mam " + str(wiek) + " lat")
print("Mój wzrost to " + str(wzrost) + " cm")

#Zadanie 4
#Do zmiennej Cena przypisz cenę produktu równą 39.99 PLN oraz do zmiennej Rabat
#przypisz wartość 0.2 (rabat 20%). Następnie policz cenę tego produktu po zastosowaniu
#podanego rabatu. Wynik wydrukuj do konsoli. Zwróć uwagę na odpowiednie
#formatowanie tekstu w funkcji print() tak, aby końcowa cena produktu została
#wyświetlona tylko do drugiego miejsca po przecinku.

cena = 39.99
rabat = 0.2
cena_po_rabacie = cena - (cena * rabat)
cena_po_rabacie_sformatowana = f"{round(cena_po_rabacie, 2)} PLN"

print("Cena przecenionego produktu to: " + cena_po_rabacie_sformatowana)




