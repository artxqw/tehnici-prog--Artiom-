import socket

# 1) VARIABILE si tipuri: pune intr-un dict o tinta si portul ei
tinta = {"nume": "example.com", "port": 443}

# 2) LISTA + for: tipareste fiecare port din lista de mai jos
porturi = [22, 80, 443]
for p in porturi:
    print(p)


# 3) FUNCTIE cu return: scrie deschis(gazda, port) -> bool
def deschis(gazda, port):
    try:
        with socket.create_connection((gazda, port), timeout=1):
            return True
    except OSError:
        return False


# 4) LIST COMPREHENSION: din porturi, pastreaza doar cele > 80
mari = [p for p in porturi if p > 80]

# 5) TRY/EXCEPT: converteste "abc" la int fara sa crape programul
try:
    int("abc")
except ValueError:
    print("nu e numar")
