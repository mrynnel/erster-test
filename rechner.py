def addieren(a, b):
    return a + b

def subtrahieren(a, b):
    return a - b

def multiplizieren(a, b):
    return a * b

def dividieren(a, b):
    if b == 0:
        raise ValueError("Division durch Null ist nicht erlaubt.")
    return a / b

def berechnen(a, operator, b):
    operationen = {
        "+": addieren,
        "-": subtrahieren,
        "*": multiplizieren,
        "/": dividieren,
    }
    if operator not in operationen:
        raise ValueError(f"Unbekannter Operator: {operator}")
    return operationen[operator](a, b)

def main():
    print("Taschenrechner — 'q' zum Beenden")
    while True:
        eingabe = input("\nRechnung (z.B. 3 + 4): ").strip()
        if eingabe.lower() == "q":
            break
        teile = eingabe.split()
        if len(teile) != 3:
            print("Format: Zahl Operator Zahl (z.B. 3 + 4)")
            continue
        try:
            a, operator, b = float(teile[0]), teile[1], float(teile[2])
            ergebnis = berechnen(a, operator, b)
            print(f"= {ergebnis:g}")
        except ValueError as e:
            print(f"Fehler: {e}")

if __name__ == "__main__":
    main()
