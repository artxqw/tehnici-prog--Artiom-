import argparse
import json
import os
from dataclasses import asdict
from arsenal.privesc.enum import enumereaza
from arsenal.aparare.parse_auth import citeste_esecuri, pe_ip
from arsenal.aparare.detector import suspecti
from arsenal.windows.inventar import Inventar
from arsenal.forensics.amprente import scaneaza
from arsenal.recon import adrese


def ruleaza_misiune(d):
    raport = {}
    try:
        raport["privesc"] = enumereaza(d)
    except Exception as e:
        raport["privesc"] = f"eroare: {e}"

    try:
        raport["aparare"] = suspecti(pe_ip(citeste_esecuri(os.path.join(d, "auth.log"))))
    except Exception as e:
        raport["aparare"] = f"eroare: {e}"

    try:
        raport["windows"] = [
            asdict(p)
            for p in Inventar.din_json(os.path.join(d, "procese.json")).suspecte()
        ]
    except Exception as e:
        raport["windows"] = f"eroare: {e}"

    try:
        raport["forensics"] = scaneaza(os.path.join(d, "probe"))
    except Exception as e:
        raport["forensics"] = f"eroare: {e}"

    return raport


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tinta")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()

    if os.path.isdir(a.tinta):
        raport = ruleaza_misiune(a.tinta)
        with open("raport_misiune.json", "w", encoding="utf-8") as f:
            json.dump(raport, f, indent=2, ensure_ascii=False)
        print("Raport salvat in raport_misiune.json")
    else:
        fisa = {"tinta": a.tinta, "dns": adrese(a.tinta)}
        if a.json:
            with open("arsenal/fisa.json", "w", encoding="utf-8") as f:
                json.dump(fisa, f, indent=2, ensure_ascii=False)
        print(fisa)


if __name__ == "__main__":
    main()
