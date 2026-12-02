# Raport de evaluare — Misiunea X

## Rezumat

În urma evaluării au fost identificate **3 constatări cu risc mare** care necesită remediere imediată:

1. **SUID periculos (`privesc`)**: binarele `python3` și `awk` au bitul SUID activ, permițând escaladarea privilegiilor către un shell ca `root`.
2. **Atac brute force (`aparare`)**: au fost detectate 12 încercări de autentificare de tip brute force provenind de la adresa IP `198.51.100.23`.
3. **Proces mascat și ștergere de jurnale (`windows`)**: procesul `winlogon.exe` rulează din directorul `Roaming` (tehnică de tip *masquerading* / nume furat), iar jurnalul de securitate a fost șters (Event ID `1102`).

Suplimentar, în etapa de **forensics** au fost amprentate 5 fișiere, dintre care `citeste.txt` nu prezintă semnătură.

---

## Constatări

### 1. Escaladare de privilegii (`privesc`)
- **Loc:** Binarele `python3` și `awk` (permisiuni SUID pe sistemul analizat)
- **Risc:** **Mare**
- **Descriere:** Binarele `python3` și `awk` au bitul SUID configurat, ceea ce permite unui utilizator neprivilegiat să obțină un shell cu drepturi de `root`.

### 2. Apărare și detecție (`aparare`)
- **Loc:** Jurnalele de autentificare / modulul `aparare` (sursă: `198.51.100.23`)
- **Risc:** **Mare**
- **Descriere:** A fost identificat un atac de tip brute force din partea adresei IP `198.51.100.23`, cu un total de 12 încercări.

### 3. Analiză Windows (`windows`)
- **Loc:** Directorul `Roaming` (`winlogon.exe`) și Jurnalul de Securitate Windows (Event ID `1102`)
- **Risc:** **Mare**
- **Descriere:**
  - Procesul `winlogon.exe` rulează dintr-o locație nelegitimă (`Roaming`), indicând folosirea unui nume de proces legitim pentru mascare (nume furat).
  - Jurnalul de audit/securitate a fost șters (eveniment `1102`), acțiune specifică încercării de a ascunde urmele activității.

### 4. Investigație digitală (`forensics`)
- **Loc:** Setul de 5 fișiere amprentate / `citeste.txt`
- **Risc:** **Mediu / De verificat** *(integritate/autenticitate neconfirmată)*
- **Descriere:** Au fost amprentate 5 fișiere; fișierul `citeste.txt` a fost identificat fără semnătură.

---

## Dovezi

Pentru reproducerea integrală a verificărilor și a rezultatelor se utilizează următoarele surse și comenzi:

- **Fișier de date / rezultat:** `raport_misiune.json`
- **Comenzi de reproducere:** Comenzile din **Lucrarea A**, grupate pe domeniile evaluate:
  - `privesc`: verificarea binarelor cu bitul SUID activ (`python3`, `awk`).
  - `aparare`: extragerea și numărarea încercărilor eșuate / brute force pentru IP-ul `198.51.100.23` (12 încercări).
  - `windows`: verificarea căii de execuție pentru `winlogon.exe` (în `Roaming`) și interogarea evenimentelor de ștergere a jurnalului (Event ID `1102`).
  - `forensics`: calcularea amprentelor (hash-urilor) pentru cele 5 fișiere și verificarea semnăturii pentru `citeste.txt`.
