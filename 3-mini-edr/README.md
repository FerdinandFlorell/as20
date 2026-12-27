\# Övning 3: AV/EDR-test med EICAR



Testar hur Windows Defender reagerar på den ofarliga EICAR-testfilen.



\## Körning

\- `python av-test.py` kontrollerar OS, beräknar SHA-256, skapar testfilen och kontrollerar om AV har agerat.

\- `.\\get-telemetry.ps1` hämtar Event ID 1116 och 1117 från Defender-loggen.



\## Resultat

\- Hotnamn: Virus:DOS/EICAR\_Test\_File

\- Allvarlighetsgrad: Severe

\- Åtgärd: Quarantine

\- Upptäckt av: Real-Time Protection

\- VirusTotal: 65 av 67 motorer flaggade filen



\## Skärmdump

!\[Körning, logg och VirusTotal](dump.png)

