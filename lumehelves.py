from turtle import *
import os

failinimi = "kasud.txt"


if not os.path.exists(failinimi):
    with open(failinimi, "w", encoding="UTF-8") as f:
        f.write("otse,80\n")
        f.write("tagasi,40\n")
        f.write("vasak,45\n")
        f.write("otse,30\n")
        f.write("tagasi,30\n")
        f.write("parem,90\n")
        f.write("otse,30\n")
        f.write("tagasi,30\n")
        f.write("vasak,45\n")
        f.write("tagasi,40\n")

speed(0)

# 
for haru in range(6):
    fail = open(failinimi, encoding="UTF-8")
    for rida in fail:
        rida = rida.strip()
        if not rida:
            continue
        command = rida.split(",")
        kask = command[0].strip().lower()
        vaartus = int(command[1].strip())

        if kask == "otse":
            forward(vaartus)
        elif kask == "tagasi":
            back(vaartus)
        elif kask == "vasak":
            left(vaartus)
        elif kask == "parem":
            right(vaartus)
    fail.close()
    right(60)

done()