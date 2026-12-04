ostukorv = []

while True:
    toode = input("Lisa toode ostukorvi (toote nimi) või vaata sisestatuid tooteid ('q'): ").strip()
    if toode.lower() == "q":
        break
    if toode != "":
        ostukorv.append(toode.lower())

ostukorv.sort()

print(f"Ostukorvis on {len(ostukorv)} toodet:")
while ostukorv:
    print(ostukorv.pop(0).capitalize())