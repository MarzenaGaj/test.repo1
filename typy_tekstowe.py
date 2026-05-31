#str (string)
#Typ prosty/prymitywny

miasto="Katowice"
nazwisko='Kowalski'

sprawdz_typ=type(nazwisko)

print(sprawdz_typ)

fraza="John's"

#konkatenacja
jezyk=('Python')
typ_jezyka="backendowy"

zdanie= jezyk + "to popularny jezyk programowania"
zdanie2="Moj ulubiony jezyk" + jezyk + ".Jest on"+typ_jezyka+"."
zdanie3=f"Moj ulubiony jezyk {jezyk}.Jest on {typ_jezyka}."


print(zdanie2)
print(zdanie3)


film='haRRy poter'

duza_litera=film.upper()
tytul=film.title()
zastap_znaki=film.replace("R","_")

policz=film.count("R")

print(policz)


print(duza_litera)
print(film)

akapit="To jest moj tekst"
pierwsza_litera=akapit[0]
ostatnia_litera=akapit[-1]
fragment=akapit[0:7]

print(pierwsza_litera)
print(ostatnia_litera)
print(fragment)

miasto="Krakow"
nazwisko="Gajczewska"
imie="Marzena"

zdanie= f'to jest {imie} {nazwisko} Jej miejsce urodzenia to: {miasto}'
print(zdanie)


result = "to jest krótkie zdanie na temat Marzena"
zmienione_result = result.replace(" ", "-")
print(zmienione_result)

#Zad. 3
greeting = "hello world"
dl = greeting.__len__()
print(dl)

duze = greeting.upper()
print(duze)

pierwsza_duza = greeting.title()
print(pierwsza_duza)

movie = "lord of the rings"
title_correct = movie.title()
print(title_correct)

movie = "dzisiaj jest sobota"
litera_nr5 = movie[4]
print(litera_nr5)
