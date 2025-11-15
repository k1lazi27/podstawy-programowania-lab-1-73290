import random
#A) Zmodyfikuj skrypt tak, aby długość przejechanej drogi była generowana losowo
#(liczba całkowita z zakresu ), a użytkownik podawał aktualną cenę paliwa za litr.

droga = random.randint(1, 1000)
spalanie = 6.1
cena_paliwa = float(input("Podaj cenę paliwa za litr : "))

zuzycie_paliwa = round((spalanie / 100) * droga, 2)
koszt_podrozy = round(zuzycie_paliwa * cena_paliwa, 2)

print("Przewidywane zużycie paliwa " + str(zuzycie_paliwa) + " l, a szacowany koszt podrozy " + str(koszt_podrozy) + " zł. Dystans podróży: " + str(droga) + " km")

#B) Zmodyfikuj zadania 6 tak, aby wyświetlanie wyników wykorzystywało f-string.
print(f"Przewidywane zużycie paliwa {zuzycie_paliwa} l, a szacowany koszt podrozy {koszt_podrozy} zł. Dystans podróży: {droga} km")