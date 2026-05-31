#bool
#typ prosty/prymiywny

# prawa=True
# falsz=False
#
# a="abc"
#
# sprawdz=a.isnumeric()
# print(sprawdz)
#
# sprawdz2=a.islower()
# print(sprawdz2)
#
# x=7>4
# print(x)
# y=7<4
# print(y)

a=15

# #blok kodu if
# if a >= 10:
#     print("zgadza się")
#     print("kolejna operacja")
#     print("jeszcze jedna")
#
# else:
#     print("liczba jest za mała")




# user_country = "Polska"
#
# if user_country == "Polska" or user_country == "Czechy" or user_country == "Niemcy":
#     print('Witaj w panelu zamówień')
# else:
#     print('Dostawa towaru niemożliwa')

from datetime import datetime
aktualna_godzina = datetime.now().hour


if 6 <= aktualna_godzina < 12:
    print("Good Morning")
elif 12 <= aktualna_godzina < 18:
    print("Good Afternoon")
else:
    print("Good Evening")