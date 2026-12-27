import platform
import hashlib
import os
import time

system = platform.system()

if system == "Windows":
    # Fortsätt med Windows-specifik kod
    print("Windows upptäckt. Scriptet fortsätter..")
elif system == "Linux":
    print("Linux upptäckt. Detta script är avsett för Windows.")
    exit()
elif system == "Darwin":
    print("macOS upptäckt. Detta script är avsett för Windows.")
    exit()
else:
    print(f"Okänt operativsystem ({system}). Detta script är avsett för Windows. Avbryter körning.")
    exit()

# EICAR-teststrängen (ofarlig). r"..." gör att \ bevaras exakt
eicar_str = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

# Beräkna SHA-256 och skriv ut länk till VirusTotal
sha256_hash = hashlib.sha256(eicar_str.encode("utf-8")).hexdigest()
print(f"[*] EICAR SHA-256 : {sha256_hash}")
print(f"[*] VirusTotal    : https://www.virustotal.com/gui/file/{sha256_hash}")

# Skapa filen i Hämtade filer
filnamn = os.path.join(os.path.expanduser("~"), "Downloads", "AV-TEST-NOT-DANGEROUS.txt")

try:
    with open(filnamn, "w", encoding="ascii") as f:
        f.write(eicar_str)
    print(f"[*] Filen skapad: {filnamn}")
except OSError as e:
    print(f"[!] Kunde inte skriva filen: {e}")
    print("[!] Kan bero på AV eller behörighet, kontrollera loggen.")
    exit()

# Ge antiviruset tid att reagera
time.sleep(3)

# Finns filen kvar och går den att läsa?
try:
    with open(filnamn, "r", encoding="ascii") as f:
        fil_innehåll = f.read()
    if fil_innehåll == eicar_str:
        print("[!] Filen finns kvar oförändrad. AV har inte agerat.")
    else:
        print("[?] Filen finns kvar men innehållet har ändrats.")
except OSError as e:
    print(f"[+] Filen kunde inte läsas: {e}")
    print("[+] AV har troligen tagit bort eller karantänsatt den.")