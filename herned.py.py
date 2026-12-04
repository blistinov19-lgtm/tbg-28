def arvuta_kulvamine():
    pikkus = float(input("Mis on ühe peenra pikkus cm? "))
    peenrad = int(input("Mitu peenart on? "))
    pakis = int(input("Kui palju herneid on pakis? "))

    # На одной грядке 2 ряда, шаг между семенами 5 см
    seemneid_rea_kohta = pikkus / 5
    seemneid_peenral = seemneid_rea_kohta * 2
    herned_kokku = int(seemneid_peenral * peenrad)
    pakid_kokku = round(herned_kokku / pakis, 2)

    print(f"{peenrad}-le {pikkus:g} cm pikkusele peenrale kulub {herned_kokku} hernest.")
    print(f"Selle jaoks on vaja {pakid_kokku} pakki herneid.")


if __name__ == "__main__":
    arvuta_kulvamine()