import sys

def AFD(cadena):
    e = "q1"

    for s in cadena:

        if s != "0" and s != "1":
            return False

        if e == "q1":
            if s == "0":
                e = "q2"
            else:
                e = "q3"

        elif e == "q2":
            e = "q2"

        elif e == "q3":
            e = "q3"

    return e == "q2"


Entrada_txt = sys.argv[1]

with open(Entrada_txt, "r") as f:
    for linea in f:
        cadena = linea.strip()

        if AFD(cadena):
            print("ACEPTA")
        else:
            print("NO ACEPTA")
