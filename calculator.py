print("=== Calculator Python - Iancu Andrei ===")
numar1 = float(input("Introdu primul numar:"))
numar2 = float(input("Introdu al doilea numar:"))
operatie = input("Alege operatia ( +, -, *, /) : ")
if operatie == "+":
    rezultat = numar1+numar2
elif operatie == "-":
    rezultat = numar1-numar2
elif operatie =="*":
    rezultat = numar1*numar2
elif operatie =="/":
    rezultat=numar1/numar2
else:
    rezultat=None
    print("Eroare ! - Ai introdus o operatie incorecta")
if rezultat is not None:
    print(f"Rezultatul este : {rezultat}")