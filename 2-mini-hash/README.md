# Lösenords- och MD5-hashgenerator (safe-hash.py)

Detta är ett Python-skript som genererar slumpmässiga lösenord enligt min lösenordspolicy och skriver ut **endast** deras MD5-hashar, en per rad. Skriptet är tänkt för utbildningsbruk, till exempel för att testa hashcracking med hashcat.

## Lösenordspolicy

| Regel | Värde |
| --- | --- |
| Längd | **11 tecken** |
| Teckenuppsättning | **Endast siffror `[0-9]`** |
| Antal lösenord per körning | **10 st** |
| Slumpkälla | **`secrets`** (kryptografiskt stark slump från operativsystemet) |
| Hash-algoritm | **MD5** (endast för övningssyfte) |
| Utskrift | **Endast de 10 MD5-hasharna**, en per rad — inga klartextlösenord, ingen extra text |

Motivering: 11 siffror ger `10^11` (100 miljarder) möjliga kombinationer, vilket gör rainbow-tabeller och förutsägbar slump opraktiska. `random` (Mersenne Twister) är en pseudo-slumpmässig generator och används därför inte; `secrets` hämtar slump från OS:et.

> **Säkerhetsvarning:** MD5 är kryptografiskt brutet och ska **inte** användas för riktig lösenordslagring. Använd SHA-256 eller en lösenordshashfunktion som bcrypt eller Argon2 i riktiga system.

## Så följer safe-hash.py policyn

- `PWD_LGT = 11` — lösenordens längd är 11 tecken.
- `DIGITS = "0123456789"` — endast siffror `[0-9]` tillåts.
- `NO_PASS = 10` — 10 lösenord genereras per körning.
- `secrets.choice(DIGITS)` — kryptografiskt stark slump för varje tecken.
- `print(md5_hash(password))` — skriver bara ut hash-värdet; klartextlösenordet varken skrivs ut eller sparas.

## Hur kör jag skriptet?

1. Kör skriptet direkt:

   ```bash
   ./safe-hash.py
   ```

   eller med Python:

   ```bash
   python3 safe-hash.py
   ```

2. Spara hasharna i en fil (t.ex. för hashcat):

   ```bash
   python3 safe-hash.py > my_passwords.txt
   ```

Utskriften består av exakt 10 rader med 32 hex-tecken per rad.

## Knäcka hasharna med hashcat (övning)

`crack-hash.sh` kör en mask-attack med 11 siffror:

```bash
./crack-hash.sh my_passwords.txt
```

Motsvarande manuella kommando:

```bash
hashcat -m 0 -a 3 my_passwords.txt '?d?d?d?d?d?d?d?d?d?d?d' -O -w 3 --force
hashcat -m 0 my_passwords.txt --show --force
```

På en CPU tar ett fullständigt genomsök av `10^11` kandidater cirka 20–25 minuter.

---
Skapat av **Ferdinand Florell**



## Resultat

![PWNED - alla 10 hashes knäckta](pwned.png)

PWNED! Alla 10 knäckta på ~7 minuter. 11 siffror? Bedårande. 💅




