import sys
import whois
import dns.resolver
import requests


def info_whois(domeniu):
    """Intoarce registrar, data crearii, servere de nume."""
    try:
        d = whois.whois(domeniu)
        return {
            "registrar": d.registrar,
            "creat": d.creation_date,
            "servere_nume": d.name_servers,
        }
    except Exception as e:
        return {"eroare": str(e)}


def inregistrari_dns(domeniu):
    """Intoarce o lista de linii "TIP valoare" pentru A, MX, NS, TXT."""
    rezultat = []
    for tip in ["A", "MX", "NS", "TXT"]:
        try:
            for r in dns.resolver.resolve(domeniu, tip):
                rezultat.append(f"{tip} {r.to_text()}")
        except Exception:
            pass
    return rezultat


def subdomenii_ct(domeniu):
    """Intoarce un set de subdomenii din Certificate Transparency (crt.sh)."""
    url = f"https://crt.sh/?q=%25.{domeniu}&output=json"
    vazute = set()
    try:
        r = requests.get(url, timeout=25)
        r.raise_for_status()
        for row in r.json():
            for nume in row.get("name_value", "").split():
                vazute.add(nume)
    except Exception as e:
        print(f"Eroare crt.sh: {e}", file=sys.stderr)
    return vazute


def main():
    if len(sys.argv) != 2:
        print("utilizare: python recon_pasiv.py <domeniu>")
        sys.exit(1)
    domeniu = sys.argv[1]
    print("=== RAPORT RECON PASIV:", domeniu, "===")

    print("\n[WHOIS]")
    for cheie, valoare in info_whois(domeniu).items():
        print(f"  {cheie}: {valoare}")

    print("\n[DNS]")
    for linie in inregistrari_dns(domeniu):
        print(f"  {linie}")

    print("\n[SUBDOMENII]")
    for sub in sorted(subdomenii_ct(domeniu)):
        print(f"  {sub}")


if __name__ == "__main__":
    main()
