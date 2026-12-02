import os
from arsenal.privesc.diferenta import cai, BAZA_DIR
from arsenal.privesc.enum import nume, GTFO


def test_doar_ce_e_nou():
    acum = {"a", "b", "c"}
    baza = {"a", "b"}
    assert acum - baza == {"c"}


def test_cai_citeste_multime(tmp_path):
    fisier = tmp_path / "suid.txt"
    fisier.write_text("# comentariu\n\n/bin/cp\n/usr/bin/find\n/bin/cp\n", encoding="utf-8")
    assert cai(str(fisier)) == {"/bin/cp", "/usr/bin/find"}


def test_start_diferenta_si_risc():
    baza = cai(os.path.join(BAZA_DIR, "start", "baza_suid.txt"))
    acum = cai(os.path.join(BAZA_DIR, "start", "suid.txt"))
    noi = acum - baza
    periculoase = [c for c in sorted(noi) if nume(c) in GTFO]

    assert len(baza) == 9
    assert len(acum) == 13
    assert len(noi) == 4
    assert len(periculoase) == 4
