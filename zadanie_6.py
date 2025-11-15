#Zadanie 6
# Napisz skrypt, który pobiera od użytkownika drogę pokonaną przez samochód oraz
# średnie spalanie (w litrach na 100 km) i wyświetli informację o przewidywanym zużyciu
# paliwa oraz o szacowanych kosztach podróży (cena paliwa 6.5 zł/l)

droga = float(input("Podaj długość pokonaną przez samochód : "))
spalanie = float(input("Podaj średnie spalanie samochodu : "))
cena_paliwa = 6.5

zuzycie_paliwa = round((spalanie / 100) * droga, 2)
koszt_podrozy = round(zuzycie_paliwa * cena_paliwa, 2)

print("Przewidywane zużycie paliwa " + str(zuzycie_paliwa) + " l, a szacowany koszt podrozy " + str(koszt_podrozy) + " zł")