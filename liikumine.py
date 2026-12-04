def leia_aeg(sihtkoht, transport):
    sihtkoht = sihtkoht.lower().strip()
    transport = transport.lower().strip()

    if sihtkoht == "töö" or sihtkoht == "tööle":
        auto_aeg = 40
    elif sihtkoht == "trenn" or sihtkoht == "trenni":
        auto_aeg = 30
    elif sihtkoht == "pood" or sihtkoht == "poodi":
        auto_aeg = 20
    else:
        return None

    if transport == "auto":
        aeg = auto_aeg
    elif transport == "buss":
        aeg = auto_aeg * 1.5
    elif transport == "ratas":
        aeg = auto_aeg * 2.5
    else:
        return None

    if float(aeg).is_integer():
        return int(aeg)
    return aeg


sihtkoht = input("Sisesta sihtkoht (töö, trenn, pood): ")
transport = input("Sisesta transpordivahend (ratas, buss, auto): ")

aeg = leia_aeg(sihtkoht, transport)

if aeg is not None:
    print(f"Ada jõuab kohale {aeg} minutiga.")
else:
    print("Vigane sihtkoht või transpordivahend.")