# Küsime kasutajalt sisendandmed
ruumi_tyyp = input("Mis tüüpi ruumiga on tegemist (toitlustus, kaubandus, teenindus, sport, üritus)? ").lower().strip()
pindala = float(input("Kui suur ruum on (m2)? "))
teenindajad = int(input("Mitu teenindajat ruumis on? "))

# Arvutame lubatud inimeste koguarvu vastavalt ruumi tüübile
if ruumi_tyyp == "toitlustus" or ruumi_tyyp == "kaubandus":
    # 50% täituvus ja 4 m2 inimese kohta
    max_inimesed = (pindala * 0.5) / 4

elif ruumi_tyyp == "teenindus":
    # 25% täituvus ja 4 m2 inimese kohta
    max_inimesed = (pindala * 0.25) / 4

elif ruumi_tyyp == "sport":
    # 25% täituvus, 4 m2 inimese kohta, kuid kokku maksimaalselt 100 inimest
    max_inimesed = (pindala * 0.25) / 4
    if max_inimesed > 100:
        max_inimesed = 100

elif ruumi_tyyp == "üritus":
    # 50% täituvus, 4 m2 inimese kohta, kuid kokku maksimaalselt 200 inimest
    max_inimesed = (pindala * 0.5) / 4
    if max_inimesed > 200:
        max_inimesed = 200

else:
    print("Tundmatu ruumi tüüp!")
    max_inimesed = None

# Lahutame teenindajad ja väljastame tulemuse
if max_inimesed is not None:
    lubatud_kylastajad = max_inimesed - teenindajad
    
    # Vormindame arvu (kui on täisarv, nt 70.0 -> 70, muidu nt 14.75)
    if lubatud_kylastajad.is_integer():
        lubatud_kylastajad = int(lubatud_kylastajad)
    if pindala.is_integer():
        pindala = int(pindala)

    print(f"{pindala} m2 ruumi on lubatud maksimaalselt {lubatud_kylastajad} inimest juhul kui ruumis on {teenindajad} teenindajat.")