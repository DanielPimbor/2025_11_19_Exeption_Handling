"""1. Feladat
Írj egy programot, ami a felhasználótól három egész számot számot kér be egyesével,
ezeket eltárolja egy listában, majd a képernyőre kiírja a lista tartalmát! Ha a felhasználó nem számot ad meg,
kapjon hibaüzenetet, és ismétlődjön meg a bekérés! """



szamok = []

while True:
    try:
        szam1 = int(input('Add meg az első egész számot! '))
        szam2 = int(input('Add meg a második egész számot! '))
        szam3 = int(input('Add meg a harmadik egész számot! '))
        break

    except ValueError:
        print("Valueerror, kérlek egész számot adj meg ")
        

szamok = [szam1, szam2, szam3]

print(szamok)